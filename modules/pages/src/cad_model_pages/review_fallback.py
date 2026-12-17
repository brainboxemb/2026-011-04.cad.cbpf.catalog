"""CLI for determining whether a TEST package needs earlier CAD files."""
from .scope_review import fallback_main

if __name__ == "__main__":
    raise SystemExit(fallback_main())
