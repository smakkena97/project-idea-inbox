# Telegram Idea Inbox

This workspace turns Telegram messages into resumable starter plans.

## How It Works

1. Create a free Telegram bot with BotFather.
2. Put the bot token in `.env`.
3. Run the local poller on your Mac.
4. New Telegram messages are stored in `inbox/`.
5. The processor turns each inbox item into a starter plan in `plans/`.

Everything here uses Python's standard library, so there are no paid services or package installs required.

## Workspace Layout

- `inbox/` raw normalized Telegram messages
- `plans/` generated starter plans
- `status/` polling offsets and processed markers
- `scripts/` local poller and planner
- `tests/` lightweight regression tests
- `docs/` setup notes and scheduling templates

## Quick Start

1. Open `.env`.
2. Fill in `TELEGRAM_BOT_TOKEN`.
3. Optionally set `TELEGRAM_ALLOWED_CHAT_ID` after your first successful poll.
4. Run:

```bash
python3 /Users/sreemakkena/Desktop/Projects/project-idea-inbox/scripts/run_cycle.py
```

## Manual Test Flow

1. Message your bot from Telegram on your iPhone.
2. Run the command above.
3. Open the generated plan in `plans/`.

## Files You Will Use Most

- [run_cycle.py](/Users/sreemakkena/Desktop/Projects/project-idea-inbox/scripts/run_cycle.py)
- [fetch_telegram_updates.py](/Users/sreemakkena/Desktop/Projects/project-idea-inbox/scripts/fetch_telegram_updates.py)
- [process_inbox.py](/Users/sreemakkena/Desktop/Projects/project-idea-inbox/scripts/process_inbox.py)
- [setup.md](/Users/sreemakkena/Desktop/Projects/project-idea-inbox/docs/setup.md)
