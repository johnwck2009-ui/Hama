# Hamama

Hamama is a Telegram game recommendation utility. It suggests a game from a curated collection of titles across mobile, PC and console.

## Features

- One-tap game recommendations.
- Each suggestion includes its genre, supported platforms, a short overview and an official game link.
- Avoids repeating the immediately previous suggestion for the same user during the current bot session.
- No external API or database required.

## Run locally

1. Install dependencies:

   `pip install -r requirements.txt`

2. Set your Telegram bot token as an environment variable named `BOT_TOKEN`.

3. Start the bot:

   `python bot.py`

## Deploy on Render

Create a Background Worker, connect this repository, use `pip install -r requirements.txt` as the build command and `python bot.py` as the start command. Add `BOT_TOKEN` under Environment.

The bot sets its Telegram About and Description automatically when it starts.
