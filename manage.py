#!/usr/bin/env python
"""Root-level manage.py wrapper that delegates to backend/manage.py.

Allows developers to run `python manage.py <command>` from either the
repository root or the `backend/` directory.
"""
import sys
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from manage import main  # noqa: E402

if __name__ == "__main__":
    main()
