#!/usr/bin/env python3

import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Dict, List

from common import ensure_workspace, first_non_empty_line, get_root, load_env_file, slugify, timestamp_from_epoch, write_json


def load_config(root: Path) -> Dict[str, str]:
    env_values = load_env_file(root / ".env")
    return {
        "token": os.environ.get("TELEGRAM_BOT_TOKEN") or env_values.get("TELEGRAM_BOT_TOKEN", ""),
        "allowed_chat_id": os.environ.get("TELEGRAM_ALLOWED_CHAT_ID") or env_values.get("TELEGRAM_ALLOWED_CHAT_ID", ""),
    }


def get_offset(status_dir: Path) -> int:
    offset_path = status_dir / "telegram_offset.txt"
    if not offset_path.exists():
        return 0
    raw = offset_path.read_text().strip()
    return int(raw) if raw else 0


def save_offset(status_dir: Path, offset: int) -> None:
    (status_dir / "telegram_offset.txt").write_text(f"{offset}\n")


def fetch_updates(token: str, offset: int) -> List[Dict]:
    params = urllib.parse.urlencode({"timeout": 1, "offset": offset})
    url = f"https://api.telegram.org/bot{token}/getUpdates?{params}"
    with urllib.request.urlopen(url, timeout=20) as response:
        payload = json.loads(response.read().decode("utf-8"))
    if not payload.get("ok"):
        raise RuntimeError(f"Telegram API error: {payload}")
    return payload.get("result", [])


def normalize_update(update: Dict) -> Dict:
    message = update.get("message") or update.get("edited_message") or {}
    chat = message.get("chat") or {}
    sender = message.get("from") or {}
    text = message.get("text") or message.get("caption") or ""
    sent_at = int(message.get("date") or 0)
    title = first_non_empty_line(text)[:80] if text else f"telegram-{update['update_id']}"
    return {
        "source": "telegram",
        "update_id": update["update_id"],
        "message_id": message.get("message_id"),
        "chat_id": str(chat.get("id", "")),
        "chat_type": chat.get("type", ""),
        "sender_id": str(sender.get("id", "")),
        "sender_username": sender.get("username", ""),
        "sender_name": " ".join(part for part in [sender.get("first_name", ""), sender.get("last_name", "")] if part).strip(),
        "received_at": sent_at,
        "received_at_iso": timestamp_from_epoch(sent_at) if sent_at else "",
        "title": title,
        "text": text.strip(),
    }


def store_update(root: Path, normalized: Dict) -> Path:
    stem = f"{normalized['received_at_iso']}-{normalized['update_id']}-{slugify(normalized['title'])}"
    inbox_path = root / "inbox" / f"{stem}.json"
    if not inbox_path.exists():
        write_json(inbox_path, normalized)
    return inbox_path


def main() -> int:
    root = get_root()
    ensure_workspace(root)
    config = load_config(root)
    token = config["token"]
    if not token or token == "replace_me":
        print("Missing TELEGRAM_BOT_TOKEN in .env or environment.", file=sys.stderr)
        return 1

    offset = get_offset(root / "status")
    try:
        updates = fetch_updates(token, offset)
    except Exception as exc:
        print(f"Failed to fetch Telegram updates: {exc}", file=sys.stderr)
        return 1
    stored = 0
    max_offset = offset

    for update in updates:
        update_id = int(update["update_id"])
        max_offset = max(max_offset, update_id + 1)
        normalized = normalize_update(update)
        if not normalized["text"]:
            continue
        allowed_chat_id = config["allowed_chat_id"]
        if allowed_chat_id and normalized["chat_id"] != allowed_chat_id:
            continue
        store_update(root, normalized)
        stored += 1

    save_offset(root / "status", max_offset)
    print(f"Fetched {len(updates)} updates, stored {stored} idea(s).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
