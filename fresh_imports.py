"""Avoid stale timestamp-based bytecode after rapid, same-size teaching edits.

Only remove the exact interpreter cache for the two local source modules.
Never remove source, data, tests, dependencies or a whole cache directory.
"""
from importlib.util import cache_from_source
from pathlib import Path
import sys

def refresh_project_modules():
    root = Path(__file__).resolve().parent
    # Use the project's own cache, not an externally configured cache prefix.
    sys.pycache_prefix = None
    for name in ("functions.py", "schemas.py"):
        source = root / name
        if source.is_file():
            cached = Path(cache_from_source(str(source)))
            if cached.parent.resolve() == root / "__pycache__":
                cached.unlink(missing_ok=True)
            else:
                raise RuntimeError("Unexpected project bytecode cache location")
