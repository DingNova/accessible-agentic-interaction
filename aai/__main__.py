"""Allow ``python -m aai ...`` from any working directory."""

from .cli import main

raise SystemExit(main())
