"""Start the bot with long polling and register the handlers."""

import asyncio
import logging
import os
import sys

from telegram.ext import Application, CommandHandler, MessageHandler, filters

from handlers import about, fallback, hello, help_command, start

MISSING_TOKEN_MESSAGE = (
    "Error: the environment variable BOT_TOKEN is not set.\n"
    "Set it first, for example: export BOT_TOKEN=\"your-token-here\"\n"
    "Or put BOT_TOKEN=your-token-here in the .env file next to README.md.\n"
    "See README.md for the full steps."
)

ENV_PATH = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".env"
)


def load_env_file(path):
    """Set variables that are missing from a simple KEY=value file."""
    try:
        with open(path, encoding="utf-8") as env_file:
            lines = env_file.readlines()
    except OSError:
        return

    for line in lines:
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        if key and value and key not in os.environ:
            os.environ[key] = value


def get_token():
    """Return the token from the environment, or stop with a clear error."""
    token = os.environ.get("BOT_TOKEN", "").strip()
    if not token:
        sys.exit(MISSING_TOKEN_MESSAGE)
    return token


def main():
    logging.basicConfig(
        format="%(asctime)s %(levelname)s %(message)s",
        level=logging.INFO,
    )

    # httpx writes every request URL at INFO, and the URL contains the token.
    logging.getLogger("httpx").setLevel(logging.WARNING)

    load_env_file(ENV_PATH)

    application = Application.builder().token(get_token()).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("hello", hello))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("about", about))
    # Registered last: catches unknown commands and any other text.
    application.add_handler(MessageHandler(filters.ALL, fallback))

    logging.getLogger("bot").info("Bot started. Send /start in Telegram.")

    # Python 3.15 no longer creates an event loop on demand, and
    # python-telegram-bot 21 asks asyncio.get_event_loop() for one.
    asyncio.set_event_loop(asyncio.new_event_loop())

    # Long polling. No webhook, no public URL.
    application.run_polling()


if __name__ == "__main__":
    main()
