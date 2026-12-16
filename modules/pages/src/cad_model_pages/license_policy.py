"""Read the recorded design policy without applying it to older sources."""
import json
from pathlib import Path
import subprocess

from .verify import PagesVerificationError


def read_license_policy(repo: Path, source_commit: str) -> dict:
    """Return policy metadata only when both tracked source files exist."""
    def git(*args):
        result = subprocess.run(["git", "-C", str(repo), *args],
                                capture_output=True)
        if result.returncode:
            raise PagesVerificationError("cannot read source license policy")
        return result.stdout

    entries = {}
    for line in git("ls-tree", source_commit, "--", "LICENSE.policy.json",
                    "LICENSE.md").decode().splitlines():
        header, name = line.split("\t", 1)
        mode, kind, oid = header.split()
        entries[name] = (mode, kind, oid)
    if "LICENSE.policy.json" not in entries:
        return {}
    if not all(name in entries and entries[name][:2] == ("100644", "blob")
               for name in ("LICENSE.policy.json", "LICENSE.md")):
        raise PagesVerificationError("invalid or incomplete source license policy")
    try:
        data = json.loads(git("cat-file", "blob", entries["LICENSE.policy.json"][2]))
    except (ValueError, UnicodeError) as exc:
        raise PagesVerificationError("invalid source license policy") from exc
    if (not isinstance(data, dict) or data.get("schema") != 1
            or data.get("notice") != "LICENSE.md"
            or not isinstance(data.get("exceptions"), str) or not data["exceptions"]):
        raise PagesVerificationError("invalid source license policy")
    for key, spdx, url in (
        ("designs", "CC-BY-NC-SA-4.0", "https://creativecommons.org/licenses/by-nc-sa/4.0/"),
        ("software", "MIT", "https://opensource.org/license/mit"),
    ):
        item = data.get(key)
        if (not isinstance(item, dict) or item.get("spdx") != spdx
                or item.get("url") != url or not isinstance(item.get("scope"), str)
                or not item["scope"]):
            raise PagesVerificationError("invalid scoped license terms")
    if (not isinstance(data["designs"].get("attribution"), str)
            or not data["designs"]["attribution"]):
        raise PagesVerificationError("missing design attribution")
    return data
