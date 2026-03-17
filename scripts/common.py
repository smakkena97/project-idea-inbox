import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Iterable, List


DEFAULT_ROOT = Path("/Users/sreemakkena/Desktop/Projects/project-idea-inbox")


def load_env_file(env_path: Path) -> Dict[str, str]:
    values: Dict[str, str] = {}
    if not env_path.exists():
        return values
    for raw_line in env_path.read_text().splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        values[key.strip()] = value.strip()
    return values


def get_root() -> Path:
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent
    env_values = load_env_file(project_root / ".env")
    configured = os.environ.get("INBOX_ROOT") or env_values.get("INBOX_ROOT")
    return Path(configured).expanduser() if configured else project_root


def ensure_workspace(root: Path) -> None:
    for name in ("inbox", "plans", "status"):
        (root / name).mkdir(parents=True, exist_ok=True)


def slugify(text: str, fallback: str = "idea") -> str:
    cleaned = re.sub(r"[^a-zA-Z0-9]+", "-", text.lower()).strip("-")
    return cleaned[:60] or fallback


def first_non_empty_line(text: str) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if stripped:
            return stripped
    return ""


def timestamp_from_epoch(epoch_seconds: int) -> str:
    dt = datetime.fromtimestamp(epoch_seconds, tz=timezone.utc)
    return dt.strftime("%Y-%m-%dT%H-%M-%SZ")


def read_json(path: Path) -> Dict:
    return json.loads(path.read_text())


def write_json(path: Path, payload: Dict) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")


def sentenceize(text: str) -> str:
    stripped = " ".join(text.split())
    if not stripped:
        return ""
    if stripped[-1] not in ".!?":
        return stripped + "."
    return stripped


def bullet_list(lines: Iterable[str]) -> str:
    return "\n".join(f"- {line}" for line in lines)


def compact_lines(text: str) -> List[str]:
    return [line.strip() for line in text.splitlines() if line.strip()]
