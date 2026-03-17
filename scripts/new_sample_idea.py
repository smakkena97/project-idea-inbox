#!/usr/bin/env python3

from datetime import datetime, timezone
from pathlib import Path

from common import get_root, slugify, write_json


def main() -> int:
    root = get_root()
    now = datetime.now(timezone.utc)
    title = "Build a small app that turns saved project ideas into weekly plans"
    payload = {
        "source": "telegram",
        "update_id": 999999,
        "message_id": 1,
        "chat_id": "local-test",
        "chat_type": "private",
        "sender_id": "local-test",
        "sender_username": "local",
        "sender_name": "Local Test",
        "received_at": int(now.timestamp()),
        "received_at_iso": now.strftime("%Y-%m-%dT%H-%M-%SZ"),
        "title": title,
        "text": title + "\n\nIt should help me quickly sort ideas, start a first draft, and keep momentum when I come back later.",
    }
    stem = f"{payload['received_at_iso']}-{payload['update_id']}-{slugify(payload['title'])}"
    path = root / "inbox" / f"{stem}.json"
    write_json(path, payload)
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
