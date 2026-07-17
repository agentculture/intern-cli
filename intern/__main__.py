"""Entry point for ``python -m intern``."""

from __future__ import annotations

import sys

from intern.cli import main

if __name__ == "__main__":
    sys.exit(main())
