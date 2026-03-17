# Setup Guide

## 1. Create the Telegram Bot

1. Open Telegram on your iPhone.
2. Search for `@BotFather`.
3. Send `/newbot`.
4. Pick a bot name and a bot username.
5. Copy the bot token.

## 2. Add the Token Locally

Open `.env` and fill in:

```bash
TELEGRAM_BOT_TOKEN=your_bot_token
```

You can leave `TELEGRAM_ALLOWED_CHAT_ID` blank for the first run.

## 3. Find Your Chat ID

1. Message your bot once from Telegram.
2. Run:

```bash
python3 /Users/sreemakkena/Desktop/Projects/project-idea-inbox/scripts/fetch_telegram_updates.py
```

3. Open the newest JSON file in `inbox/` and copy the `chat_id`.
4. Put that value into `.env` as `TELEGRAM_ALLOWED_CHAT_ID`.

This makes the inbox ignore messages from other chats.

## 4. Run the Full Cycle

```bash
python3 /Users/sreemakkena/Desktop/Projects/project-idea-inbox/scripts/run_cycle.py
```

That will:

1. Poll Telegram for new messages.
2. Save them into `inbox/`.
3. Generate starter plans in `plans/`.

## 5. Schedule It

Use `launchd` on your Mac to run the cycle every few minutes. A template plist is included in [telegram-idea-inbox.plist](/Users/sreemakkena/Desktop/Projects/project-idea-inbox/docs/telegram-idea-inbox.plist).

## 6. Optional Local Test

If you want to test without Telegram first:

```bash
python3 /Users/sreemakkena/Desktop/Projects/project-idea-inbox/scripts/new_sample_idea.py
python3 /Users/sreemakkena/Desktop/Projects/project-idea-inbox/scripts/process_inbox.py
```
