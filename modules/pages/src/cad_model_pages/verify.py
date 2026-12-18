"""Verify generated model Pages against one durable build scope."""

from __future__ import annotations

import argparse
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import subprocess
import tomllib
from urllib.parse import urlsplit

import yaml


PUBLIC_SCOPES = ("main", "dev", "exp", "test")


class PagesVerificationError(RuntimeError):
    """Generated Pages do not match the accepted build scope."""


def _require_file(path: Path) -> None:
    if not path.is_file() or path.stat().st_size == 0:
        raise PagesVerificationError(f"missing file: {path}")


def _load_json(path: Path) -> dict:
    _require_file(path)
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise PagesVerificationError(f"invalid JSON: {path}: {exc}") from exc
    if not isinstance(value, dict):
        raise PagesVerificationError(f"expected JSON object: {path}")
    return value


def _load_yaml(path: Path) -> dict:
    _require_file(path)
    value = yaml.safe_load(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise PagesVerificationError(f"expected YAML mapping: {path}")
    return value


MODEL_STATUSES = ("wip", "draft", "concept", "realized", "printed")
MODEL_MATURITIES = ("low", "medium", "high")


def _validate_model_classification(model: dict, path: Path) -> None:
    """Older source snapshots may omit both presentation fields."""
    if model.get("license") not in (None, "CC-BY-NC-SA-4.0"):
        raise PagesVerificationError(f"{path}: invalid model license {model['license']!r}")
    if "status" not in model and "maturity" not in model:
        return
    for key, allowed in (("status", MODEL_STATUSES), ("maturity", MODEL_MATURITIES)):
        if model.get(key) not in allowed:
            raise PagesVerificationError(f"{path}: invalid model {key} {model.get(key)!r}")


def _metadata_for_variant(model: dict, variant_id: str, path: Path) -> dict:
    _validate_model_classification(model, path)
    variants = model.get("variants")
    if variants is None:
        return model
    if not isinstance(variants, dict):
        raise PagesVerificationError(f"model variants must be a mapping: {path}")
    value = variants.get(variant_id)
    if not isinstance(value, dict):
        raise PagesVerificationError(
            f"{path}: no presentation metadata for build variant {variant_id!r}"
        )
    # Only presentation fields are inherited. Aliases, source_files and
    # other variant-owned resources keep their existing separate contracts.
    inherited = {
        key: model[key]
        for key in ("title", "tagline", "description", "parameters", "stages", "status", "maturity", "license")
        if key in model
    }
    effective = {**inherited, **value}
    _validate_model_classification(effective, path)
    return effective


def _verify_model_license(html: str, model: dict, path: Path, policy_available: bool) -> None:
    """Check that the page shows only the declared, applicable design label."""
    expected = policy_available and model.get("license") == "CC-BY-NC-SA-4.0"
    count = html.count("data-cad-model-license=")
    if count != int(expected):
        raise PagesVerificationError(f"{path}: unexpected number of model license labels")
    if expected and ("CC BY-NC-SA 4.0" not in html or
                     "https://creativecommons.org/licenses/by-nc-sa/4.0/" not in html):
        raise PagesVerificationError(f"{path}: incomplete design license label")


def _generation_state(row: dict) -> str:
    """Use the attempt result before any retained preview."""
    review = row.get("review")
    if review is not None:
        status = review.get("build_status")
        return status if status in {"passed", "failed"} else "unknown"
    return "passed" if (row.get("native") or {}).get("sc") else "unknown"


def _owner_generation_state(rows: list[dict]) -> str:
    states = [_generation_state(row) for row in rows]
    if "failed" in states:
        return "failed"
    return "passed" if states and all(state == "passed" for state in states) else "unknown"


class _GenerationCards(HTMLParser):
    """Read generation markers on catalog cards, including minified HTML."""

    def __init__(self) -> None:
        super().__init__()
        self.states: dict[str, list[str | None]] = {}
        self.old_badges = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        fields = dict(attrs)
        classes = (fields.get("class") or "").split()
        if "cad-card-state" in classes:
            self.old_badges = True
        if tag == "a" and "cad-model-card" in classes:
            href = urlsplit(fields.get("href") or "").path
            self.states.setdefault(href, []).append(fields.get("data-cad-generation"))


def _verify_generation_card(html: str, href: str, state: str) -> None:
    cards = _GenerationCards()
    cards.feed(html)
    if cards.old_badges:
        raise PagesVerificationError("obsolete model card badge")
    matches = [value for path, values in cards.states.items()
               if path.endswith(href) for value in values]
    if not matches or any(value != state for value in matches):
        raise PagesVerificationError(f"{href}: expected generation card state {state!r}")


def _verify_no_family_variant_cards(html: str, variant_ids: set[str], context: str) -> None:
    """Only the physical owner's card belongs in the top-level catalog."""
    cards = _GenerationCards()
    cards.feed(html)
    for variant_id in sorted(variant_ids):
        href = f"/models/{variant_id}/"
        if any(path.endswith(href) for path in cards.states):
            raise PagesVerificationError(
                f"{context}: family child {variant_id!r} appears as a separate catalog card"
            )


class _AnchorLinks(HTMLParser):
    """Read actual href attributes, including minified unquoted attributes."""

    def __init__(self) -> None:
        super().__init__()
        self.targets: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "a":
            target = dict(attrs).get("href")
            if target is not None:
                self.targets.append(target)


class _AliasRedirect(HTMLParser):
    """Read Hugo's generated HTML refresh, including minified attributes."""

    def __init__(self) -> None:
        super().__init__()
        self.targets: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        fields = dict(attrs)
        if tag != "meta" or (fields.get("http-equiv") or "").lower() != "refresh":
            return
        match = re.fullmatch(r"\s*0\s*;\s*url\s*=\s*(.+)", fields.get("content") or "", re.I)
        if match:
            self.targets.append(match.group(1).strip().strip("\"'"))


def _verify_aliases(
    site: Path,
    metadata: dict,
    model_path: Path,
    variant_id: str,
    reserved: set[str],
) -> None:
    """Verify unique model-local legacy slugs and their actual redirect target."""
    aliases = metadata.get("aliases", [])
    if not isinstance(aliases, list):
        raise PagesVerificationError(f"{model_path}: aliases must be a list")
    for alias in aliases:
        if not isinstance(alias, str) or not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", alias):
            raise PagesVerificationError(f"{model_path}: invalid model alias {alias!r}")
        if alias in reserved:
            raise PagesVerificationError(f"{model_path}: conflicting model alias {alias!r}")
        reserved.add(alias)
        path = site / "models" / alias / "index.html"
        _require_file(path)
        parser = _AliasRedirect()
        parser.feed(path.read_text(encoding="utf-8"))
        expected = f"/models/{variant_id}/"
        if len(parser.targets) != 1 or not urlsplit(parser.targets[0]).path.endswith(expected):
            raise PagesVerificationError(f"{path}: expected redirect to {expected}")


def _extra_source_files(
    model_path: Path, root: dict, variant: dict, variant_id: str
) -> tuple[str, ...]:
    """Resolve explicit presentation sources, with the entry point excluded."""
    ci = _load_yaml(model_path.with_name("ci.yml"))
    primary = ci.get("source")
    if "variants" in ci:
        primary = next(
            (row.get("source") for row in ci["variants"] if row.get("id") == variant_id),
            None,
        )
    result: list[str] = []
    for metadata in (root, variant) if root is not variant else (root,):
        files = metadata.get("source_files", [])
        if not isinstance(files, list):
            raise PagesVerificationError(f"{model_path}: source_files must be a list")
        for name in files:
            if not isinstance(name, str) or not re.fullmatch(
                r"([A-Za-z0-9_-][A-Za-z0-9_.-]*/)*[A-Za-z0-9_-][A-Za-z0-9_.-]*\.py",
                name,
            ):
                raise PagesVerificationError(
                    f"{model_path}: invalid source_files path {name!r}"
                )
            if name == primary or name in result:
                continue
            path = model_path.parent / name
            if not path.is_file() or not path.resolve().is_relative_to(
                model_path.parent.resolve()
            ):
                raise PagesVerificationError(
                    f"{model_path}: missing or external supplementary source file {name}"
                )
            result.append(name)
    return tuple(result)


def _repository_name(repo: Path) -> str:
    config_path = repo / "site/config/_default/hugo.toml"
    _require_file(config_path)
    config = tomllib.loads(config_path.read_text(encoding="utf-8"))
    value = config.get("params", {}).get("cadSourceRepository")
    if not isinstance(value, str) or not value:
        raise PagesVerificationError(
            f"{config_path}: missing params.cadSourceRepository"
        )
    return value


def _catalog(repo: Path) -> tuple[list[dict], list[dict]]:
    path = repo / "site/data/cad/catalog.yml"
    catalog = _load_yaml(path)
    sections = catalog.get("sections")
    groups = catalog.get("groups")
    if not isinstance(sections, list) or not sections:
        raise PagesVerificationError(f"{path}: sections must be a non-empty list")
    if not isinstance(groups, list):
        raise PagesVerificationError(f"{path}: groups must be a list")

    def validate(rows: list[dict], kind: str) -> None:
        seen: set[str] = set()
        for row in rows:
            if not isinstance(row, dict):
                raise PagesVerificationError(f"{path}: {kind} row must be a mapping")
            key = row.get("id")
            title = row.get("title")
            if not isinstance(key, str) or not key:
                raise PagesVerificationError(f"{path}: {kind} row requires id")
            if key in seen:
                raise PagesVerificationError(f"{path}: duplicate {kind} id {key!r}")
            seen.add(key)
            if not isinstance(title, str) or not title:
                raise PagesVerificationError(f"{path}: {kind} {key!r} requires title")

    validate(sections, "section")
    validate(groups, "group")
    return sections, groups


def _source_metadata_by_id(repo: Path) -> dict[str, tuple[Path, dict]]:
    """Resolve current source metadata by public model id, independent of path moves."""
    found: dict[str, tuple[Path, dict]] = {}
    for ci_path in sorted((repo / "models").rglob("ci.yml")):
        ci = _load_yaml(ci_path)
        if ci.get("kind") == "group":
            continue
        model_path = ci_path.with_name("model.yml")
        if not model_path.is_file():
            continue
        root_metadata = _load_yaml(model_path)

        variants = ci.get("variants")
        if variants is not None:
            if not isinstance(variants, list):
                raise PagesVerificationError(f"{ci_path}: variants must be a list")
            ids = [row.get("id") for row in variants if isinstance(row, dict)]
        else:
            ids = [ci.get("id")]

        for variant_id in ids:
            if not isinstance(variant_id, str) or not variant_id:
                raise PagesVerificationError(f"{ci_path}: model id is missing")
            if variant_id in found:
                raise PagesVerificationError(
                    f"duplicate source model id {variant_id!r}: "
                    f"{found[variant_id][0]} and {model_path}"
                )
            found[variant_id] = (model_path, root_metadata)
    return found


def read_build_plan(build_scope: Path) -> dict:
    """Read public model output; independent qualification is not website input."""
    plan = _load_json(build_scope / "build-plan.json")
    rows = plan.get("models")
    if plan.get("schema") != 1 or plan.get("namespace") not in PUBLIC_SCOPES:
        raise PagesVerificationError("build plan has invalid schema or namespace")
    if plan.get("publication_previews", True) is not True:
        raise PagesVerificationError("independent qualification cannot be used for Pages")
    if not isinstance(rows, list) or not rows:
        raise PagesVerificationError("build plan contains no models")
    if any(not isinstance(row, dict) or row.get("qualification_only", False) is not False
           for row in rows):
        raise PagesVerificationError("Pages require public model rows only")
    return plan


def _read_durable_scopes(build_root: Path, requested: tuple[str, ...]) -> dict[str, dict]:
    """Check only requested paths against the committed inventory."""
    # The committed tree, not the visible worktree, defines the complete
    # inventory. A deleted or sparse-omitted optional scope is not absent.
    result = subprocess.run(
        ["git", "-C", str(build_root), "ls-tree", "-z", "--name-only",
         "HEAD", "--", *requested],
        capture_output=True, text=True, check=False,
    )
    if result.returncode:
        raise PagesVerificationError(f"cannot read generated Git tree: {result.stderr.strip()}")
    committed = set(result.stdout.split("\0")) - {""}
    scopes = {}
    for scope in requested:
        path = build_root / scope
        if scope not in committed:
            if scope in ("main", "dev"):
                raise PagesVerificationError(f"required generated scope is not committed: {scope}")
            if path.exists() or path.is_symlink():
                raise PagesVerificationError(f"uncommitted generated scope: {scope}")
            continue
        if not path.exists() and not path.is_symlink():
            raise PagesVerificationError(f"committed generated scope is not materialized: {scope}")
        if path.is_symlink():
            raise PagesVerificationError(f"generated scope must be a real directory: {scope}")
        plan = read_build_plan(path)
        sha, ref = plan.get("source_sha"), plan.get("source_ref")
        if (plan["namespace"] != scope or not isinstance(sha, str)
                or not re.fullmatch(r"[0-9a-f]{40}", sha)):
            raise PagesVerificationError(f"invalid generated source identity: {scope}")
        if scope == "test":
            if (not isinstance(ref, str) or not ref or "\n" in ref or "\r" in ref
                    or ref in PUBLIC_SCOPES):
                raise PagesVerificationError("rolling test plan needs a temporary source ref")
        elif ref != scope:
            raise PagesVerificationError(f"generated scope source ref does not match: {scope}")
        scopes[scope] = plan
    return scopes


def read_durable_scopes(build_root: Path) -> dict[str, dict]:
    """Read the complete legacy assembly inventory."""
    return _read_durable_scopes(build_root, PUBLIC_SCOPES)


def read_durable_scope(build_root: Path, scope: str) -> dict:
    """Read one committed scope, independent of sibling checkout state."""
    if scope not in PUBLIC_SCOPES:
        raise PagesVerificationError(f"unknown generated scope: {scope}")
    scopes = _read_durable_scopes(build_root, (scope,))
    if scope not in scopes:
        raise PagesVerificationError(f"preview scope is not available: {scope}")
    return scopes[scope]


def _model_runtime_version(row: dict, plan: dict) -> str | None:
    """Use per-model evidence, not the most recent batch's pins for old output."""
    if "built_toolchain" in row:
        pins = row["built_toolchain"]
    elif row.get("built_source_sha") and row["built_source_sha"] == plan.get("source_sha"):
        pins = plan
    else:
        pins = None
    if pins is None:
        return None
    if (not isinstance(pins, dict) or not isinstance(pins.get("solidcraft"), dict)
            or not isinstance(pins["solidcraft"].get("version"), str)):
        raise PagesVerificationError("invalid model build toolchain")
    return pins["solidcraft"]["version"]


def verify(
    *,
    repo: Path,
    site: Path,
    build_scope: Path,
    source_repository: str | None = None,
    build_ref: str = "build",
    source_commit: str | None = None,
    renderer_root: Path | None = None,
    review_assets: str | None = None,
) -> None:
    repo = repo.resolve()
    renderer_root = renderer_root.resolve() if renderer_root is not None else repo
    site = site.resolve()
    build_scope = build_scope.resolve()

    plan = read_build_plan(build_scope)
    rows = plan["models"]
    namespace = plan["namespace"]
    repository = source_repository or _repository_name(renderer_root)
    if review_assets is not None:
        if (namespace != "test" or build_ref != "review-package"
                or not re.fullmatch(r"https://[^\s]+/test/pr-[1-9][0-9]*/cad/", review_assets)):
            raise PagesVerificationError("invalid review package asset location")
    elif build_ref != "build" and not re.fullmatch(r"[0-9a-f]{40}", build_ref):
        raise PagesVerificationError("invalid build revision")
    if source_commit is not None and not re.fullmatch(r"[0-9a-f]{40}", source_commit):
        raise PagesVerificationError("invalid source revision")
    blob_base = f"https://github.com/{repository}/blob/{build_ref}/{namespace}/"
    raw_base = f"https://raw.githubusercontent.com/{repository}/{build_ref}/{namespace}/"
    if review_assets is not None:
        blob_base = raw_base = review_assets

    solidcraft = plan.get("solidcraft")
    if not isinstance(solidcraft, dict) or not isinstance(
        solidcraft.get("version"), str
    ):
        raise PagesVerificationError("build plan lacks SolidCraft version")
    sections, groups = _catalog(renderer_root)
    section_by_id = {row["id"]: row for row in sections}
    group_by_id = {row["id"]: row for row in groups}
    source_by_id = _source_metadata_by_id(repo)
    source_ids_by_path: dict[Path, list[str]] = {}
    for source_id, (source_path, _metadata) in source_by_id.items():
        source_ids_by_path.setdefault(source_path, []).append(source_id)

    _require_file(site / "index.html")
    _require_file(site / "models" / "index.html")
    category_html: dict[str, str] = {}
    for section in sections:
        category = section["id"]
        path = site / "models" / category / "index.html"
        _require_file(path)
        html = path.read_text(encoding="utf-8")
        if "cad-model-grid" not in html or "cad-model-detail" in html:
            raise PagesVerificationError(
                f"{path}: expected a category grid, not a model detail"
            )
        category_html[category] = html

    home_html = (site / "index.html").read_text(encoding="utf-8")
    if "Recently updated models" not in home_html:
        raise PagesVerificationError("home page lacks recently-updated catalog")

    catalog_html = (site / "models" / "index.html").read_text(encoding="utf-8")
    for section in sections:
        heading = section["title"]
        if heading not in catalog_html:
            raise PagesVerificationError(
                f"model catalog lacks section heading {heading!r}"
            )

    family_variant_ids = {
        variant_id
        for variant_ids in source_ids_by_path.values()
        if len(variant_ids) > 1
        for variant_id in variant_ids
    }
    for context, html in (("home", home_html), ("catalog", catalog_html), *category_html.items()):
        _verify_no_family_variant_cards(html, family_variant_ids, context)

    reserved_aliases = set(source_by_id) | set(section_by_id) | {"owners"}
    seen: set[str] = set()
    for row in rows:
        if not isinstance(row, dict):
            raise PagesVerificationError("build-plan model row must be an object")

        variant_id = row.get("id")
        if not isinstance(variant_id, str) or not variant_id:
            raise PagesVerificationError("build-plan row requires id")
        if variant_id in seen:
            raise PagesVerificationError(f"duplicate build-plan model id: {variant_id}")
        seen.add(variant_id)

        source = source_by_id.get(variant_id)
        if source is None:
            raise PagesVerificationError(
                f"durable build model {variant_id!r} has no current source owner"
            )
        model_path, root_metadata = source

        category = root_metadata.get("section")
        if category not in section_by_id or category not in category_html:
            raise PagesVerificationError(
                f"{model_path}: unsupported section {category!r}"
            )
        group = root_metadata.get("group")
        if group is not None and group not in group_by_id:
            raise PagesVerificationError(
                f"{model_path}: unsupported group {group!r}"
            )
        owner_variant_ids = source_ids_by_path.get(model_path, [])
        has_owner_page = len(owner_variant_ids) > 1
        owner_href = None
        owner_page_path = None
        if has_owner_page:
            try:
                owner_rel = model_path.parent.relative_to(repo / "models")
            except ValueError as exc:
                raise PagesVerificationError(
                    f"{model_path}: model owner is outside models/"
                ) from exc
            owner_href = f"/models/owners/{owner_rel.as_posix()}/"
            owner_page_path = site / "models" / "owners" / owner_rel / "index.html"
            expected_catalog_href = owner_href
        else:
            expected_catalog_href = f"/models/{variant_id}/"

        if expected_catalog_href not in category_html[category]:
            raise PagesVerificationError(
                f"{category}: missing model-owner link for {variant_id}"
            )

        owner_rows = [item for item in rows if item.get("id") in owner_variant_ids]
        generation = (_owner_generation_state(owner_rows) if has_owner_page
                      else _generation_state(row))
        _verify_generation_card(category_html[category], expected_catalog_href, generation)

        if group is not None:
            group_html = category_html[category]
            group_markers = (
                f'data-cad-group="{group}"',
                f"data-cad-group={group}",
            )
            if not any(marker in group_html for marker in group_markers):
                raise PagesVerificationError(
                    f"{category}: missing structural group {group!r}"
                )
            group_title = group_by_id[group]["title"]
            if group_title not in group_html:
                raise PagesVerificationError(
                    f"{category}: missing group heading {group_title!r}"
                )

        metadata = _metadata_for_variant(root_metadata, variant_id, model_path)
        _verify_aliases(site, metadata, model_path, variant_id, reserved_aliases)
        title = metadata.get("title")
        parameters = metadata.get("parameters")
        if not isinstance(title, str) or not title:
            raise PagesVerificationError(f"{model_path}: missing model title")
        if not isinstance(parameters, str) or not parameters:
            raise PagesVerificationError(f"{model_path}: missing model parameters")

        page_root = site / "models" / variant_id
        page_path = page_root / "index.html"
        _require_file(page_path)
        html = page_path.read_text(encoding="utf-8")
        policy_available = (repo / "LICENSE.policy.json").is_file()
        _verify_model_license(html, metadata, page_path, policy_available)
        if has_owner_page:
            assert owner_href is not None
            assert owner_page_path is not None
            _require_file(owner_page_path)
            owner_html = owner_page_path.read_text(encoding="utf-8")
            _verify_model_license(owner_html, root_metadata, owner_page_path, policy_available)
            _verify_generation_card(owner_html, f"/models/{variant_id}/", _generation_state(row))
            if f"/models/{variant_id}/" not in owner_html:
                raise PagesVerificationError(
                    f"{owner_page_path}: missing variant link for {variant_id}"
                )
            if owner_href not in html:
                raise PagesVerificationError(
                    f"{page_path}: missing physical-owner back link"
                )

        for key in ("status", "maturity"):
            if key in metadata:
                marker = f"data-cad-model-{key}={metadata[key]}"
                quoted = f'data-cad-model-{key}="{metadata[key]}"'
                if marker not in html and quoted not in html:
                    raise PagesVerificationError(
                        f"{page_path}: missing rendered model {key} {metadata[key]!r}"
                    )

        runtime_version = _model_runtime_version(row, plan)
        runtime_text = (f"Built in SolidCraft {runtime_version}" if runtime_version
                        else "Build runtime not recorded")
        for expected in (
            title,
            parameters,
            runtime_text,
            f"<code>{namespace}</code>",
        ):
            if expected not in html:
                raise PagesVerificationError(
                    f"{page_path}: expected rendered text {expected!r}"
                )

        if source_commit is not None:
            prefix = f"https://github.com/{repository}/blob/{source_commit}/{model_path.parent.relative_to(repo).as_posix()}/"
            if prefix not in html or f"<code>{source_commit}</code>" not in html:
                raise PagesVerificationError(f"{variant_id}: page does not identify the displayed source checkout")
        if build_ref != "build" and f"<code>{build_ref}</code>" not in html:
            raise PagesVerificationError(f"{variant_id}: page does not identify the generated build revision")

        for source_name in ("cbpf-source.py", "model.yml", "ci.yml"):
            _require_file(page_root / source_name)

        for name in _extra_source_files(
            model_path, root_metadata, metadata, variant_id
        ):
            markers = (
                f'data-cad-source-file="{name}"',
                f"data-cad-source-file={name}",
            )
            if not any(marker in html for marker in markers):
                raise PagesVerificationError(
                    f"{page_path}: missing rendered supplementary source file {name}"
                )

        review = row.get("review")
        if review is not None:
            if namespace != "test" or review.get("source_sha") != plan["source_sha"]:
                raise PagesVerificationError("Invalid TEST review identity")
            preview = review.get("preview")
            if preview not in {"current", "reused", "stale", "unavailable"}:
                raise PagesVerificationError("Invalid TEST preview status")
            if ("TEST review" not in html or f"Build: {review['build_status']}" not in html
                    or f"Verification: {review['verification_status']}" not in html):
                raise PagesVerificationError(f"{variant_id}: missing TEST review status")
            run = plan.get("review_run")
            if run is not None:
                if (not isinstance(run, dict) or any(type(run.get(key)) is not int
                        or run[key] < 1 for key in ("id", "number", "attempt"))):
                    raise PagesVerificationError("Invalid TEST review run identity")
                url = f"https://github.com/{repository}/actions/runs/{run['id']}/attempts/{run['attempt']}"
                links = _AnchorLinks()
                links.feed(html)
                if url not in links.targets:
                    raise PagesVerificationError(f"{variant_id}: missing exact TEST CI run link")
            if preview == "stale" and ("Preview from an earlier source" not in html
                    or not row.get("built_source_sha")):
                raise PagesVerificationError(f"{variant_id}: stale preview has no provenance")
            if preview == "reused":
                origin = review.get("reused_from") or {}
                original_run = origin.get("run") or {}
                if (origin.get("source_sha") != row.get("built_source_sha")
                        or origin.get("source_sha") == plan["source_sha"]
                        or review.get("build_status") != "passed"
                        or review.get("verification_status") != "passed"
                        or any(type(original_run.get(key)) is not int or original_run[key] < 1
                               for key in ("id", "number", "attempt"))
                        or "Reused CAD preview: only presentation changed." not in html
                        or f"/actions/runs/{original_run['id']}/attempts/{original_run['attempt']}" not in html):
                    raise PagesVerificationError(f"{variant_id}: reused preview has no original proof")
            if preview == "unavailable":
                if (row.get("commands") is not None or any(row["native"].values())
                        or row.get("drawings") or row.get("snapshots")
                        or row.get("built_source_sha")
                        or "No durable model preview is available." not in html):
                    raise PagesVerificationError(f"{variant_id}: unavailable preview claims artifacts")
                continue
        commands = row.get("commands")
        if not isinstance(commands, str) or not commands:
            raise PagesVerificationError(f"{variant_id}: missing command path")
        command_path = build_scope / commands
        command_doc = _load_json(command_path)
        if not isinstance(command_doc.get("commands"), list) or not command_doc["commands"]:
            raise PagesVerificationError(
                f"{variant_id}: generated command JSON contains no commands"
            )
        if f"{blob_base}{commands}" not in html:
            raise PagesVerificationError(
                f"{variant_id}: page does not link durable command JSON"
            )

        native = row.get("native")
        if not isinstance(native, dict):
            raise PagesVerificationError(
                f"{variant_id}: missing native artifact map"
            )
        for key in ("png", "sc", "step"):
            artifact = native.get(key)
            if not isinstance(artifact, str) or not artifact:
                raise PagesVerificationError(
                    f"{variant_id}: missing native {key} path"
                )
            _require_file(build_scope / artifact)
            if key == "png":
                if f"{raw_base}{artifact}" not in html:
                    raise PagesVerificationError(
                        f"{variant_id}: preview does not use durable build image"
                    )
            elif f"{blob_base}{artifact}" not in html:
                raise PagesVerificationError(
                    f"{variant_id}: page does not link native {key}"
                )

        drawings = row.get("drawings", [])
        if not isinstance(drawings, list):
            raise PagesVerificationError(
                f"{variant_id}: drawings must be a list"
            )
        for drawing in drawings:
            if (
                not isinstance(drawing, dict)
                or not isinstance(drawing.get("name"), str)
                or not drawing["name"]
                or not isinstance(drawing.get("path"), str)
                or not drawing["path"].endswith(".pdf")
            ):
                raise PagesVerificationError(
                    f"{variant_id}: invalid drawing artifact declaration"
                )
            native_drawing = drawing.get("origin") == "cbpf-native"
            if native_drawing:
                if ("drawing" in drawing
                        or not isinstance(drawing.get("preview"), str)
                        or not isinstance(drawing.get("inspect"), str)):
                    raise PagesVerificationError(
                        f"{variant_id}: invalid CBPF native drawing evidence"
                    )
                expected_parent = Path(commands).parent / "drawings"
                pdf_path = Path(drawing["path"])
                if (pdf_path.parent != expected_parent
                        or Path(drawing["preview"]) != pdf_path.with_suffix(".png")
                        or Path(drawing["inspect"]) != pdf_path.with_suffix(".json")):
                    raise PagesVerificationError(
                        f"{variant_id}: invalid CBPF native drawing paths"
                    )
            elif (drawing.get("origin") is not None
                  or not isinstance(drawing.get("drawing"), str)
                  or not drawing["drawing"].startswith("$")):
                raise PagesVerificationError(
                    f"{variant_id}: invalid drawing artifact declaration"
                )
            artifact = drawing["path"]
            pdf = build_scope / artifact
            _require_file(pdf)
            if pdf.read_bytes()[:5] != b"%PDF-":
                raise PagesVerificationError(
                    f"{variant_id}: drawing artifact is not a PDF: {artifact}"
                )
            if f"{blob_base}{artifact}" not in html:
                raise PagesVerificationError(
                    f"{variant_id}: page does not link drawing PDF"
                )
            if f"{raw_base}{artifact}" not in html:
                raise PagesVerificationError(
                    f"{variant_id}: page does not expose drawing PDF"
                )

            preview = drawing.get("preview")
            inspection = drawing.get("inspect")
            if preview is not None or inspection is not None:
                if (
                    not isinstance(preview, str)
                    or not preview.endswith(".png")
                    or not isinstance(inspection, str)
                    or not inspection.endswith(".json")
                ):
                    raise PagesVerificationError(
                        f"{variant_id}: invalid drawing preview declaration"
                    )
                preview_file = build_scope / preview
                inspect_file = build_scope / inspection
                _require_file(preview_file)
                _require_file(inspect_file)
                if preview_file.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
                    raise PagesVerificationError(
                        f"{variant_id}: drawing preview is not a PNG"
                    )
                inspection_data = _load_json(inspect_file)
                if native_drawing and (not isinstance(inspection_data, dict)
                                       or not inspection_data.get("sheets")):
                    raise PagesVerificationError(
                        f"{variant_id}: native drawing inspection has no sheets"
                    )
                if f"{raw_base}{preview}" not in html:
                    raise PagesVerificationError(
                        f"{variant_id}: page does not expose drawing preview"
                    )
                if "cad-drawing-frame" in html:
                    raise PagesVerificationError(
                        f"{variant_id}: page still auto-loads drawing PDF"
                    )

            duplicate = page_root / "drawings" / Path(artifact).name
            if duplicate.exists():
                raise PagesVerificationError(
                    f"{variant_id}: drawing PDF duplicated in Pages: {duplicate}"
                )

        stl = native.get("stl")
        if stl:
            _require_file(build_scope / stl)
            if f"{blob_base}{stl}" not in html:
                raise PagesVerificationError(
                    f"{variant_id}: STL does not link GitHub build viewer"
                )

        generated_names = {
            "model.png",
            "model.sc",
            "model.step",
            "model.stl",
            "solidcraft.json",
        }
        snapshots = row.get("snapshots", [])
        if not isinstance(snapshots, list):
            raise PagesVerificationError(
                f"{variant_id}: snapshots must be a list"
            )
        for snapshot in snapshots:
            if (
                not isinstance(snapshot, dict)
                or not isinstance(snapshot.get("name"), str)
                or not isinstance(snapshot.get("path"), str)
            ):
                raise PagesVerificationError(
                    f"{variant_id}: invalid snapshot declaration"
                )
            _require_file(build_scope / snapshot["path"])
            generated_names.add(snapshot["name"])

        for name in generated_names:
            duplicate = page_root / name
            if duplicate.exists():
                raise PagesVerificationError(
                    f"{variant_id}: generated artifact duplicated in Pages: {duplicate}"
                )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--site", type=Path, required=True)
    parser.add_argument("--build-scope", type=Path, required=True)
    parser.add_argument("--source-repository")
    parser.add_argument("--build-ref", default="build")
    parser.add_argument("--source-commit")
    parser.add_argument("--renderer-root", type=Path)
    args = parser.parse_args(argv)

    verify(
        repo=args.repo,
        site=args.site,
        build_scope=args.build_scope,
        source_repository=args.source_repository,
        build_ref=args.build_ref,
        source_commit=args.source_commit,
        renderer_root=args.renderer_root,
    )
    print("Generated Pages link durable build artifacts without copying them")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
