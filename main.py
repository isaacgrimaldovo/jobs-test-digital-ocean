#!/usr/bin/env python3
"""Script de ejemplo para un job de App Platform."""

import os
from datetime import datetime, timezone


def main() -> None:
    now = datetime.now(timezone.utc).isoformat()
    task = os.environ.get("JOB_TASK", "example")
    print(f"[{now}] Job ejecutado: {task}")


if __name__ == "__main__":
    main()
