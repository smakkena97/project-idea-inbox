#!/usr/bin/env python3

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def run(script_name: str) -> int:
    script_path = ROOT / "scripts" / script_name
    result = subprocess.run([sys.executable, str(script_path)], cwd=str(ROOT))
    return result.returncode


def main() -> int:
    fetch_code = run("fetch_telegram_updates.py")
    if fetch_code != 0:
        return fetch_code
    return run("process_inbox.py")


if __name__ == "__main__":
    raise SystemExit(main())
