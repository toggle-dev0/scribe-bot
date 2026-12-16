"""One handler function per command, plus one fallback handler."""

import logging
from datetime import datetime

from texts import ABOUT, HELLO, HELP, OTHER_TEXT, START, UNKNOWN_COMMAND

logger = logging.getLogger("bot")


def _log_command(update, command):
    """Write one console line: time, user ID and command name."""
    user = update.effective_user
    user_id = user.id if user is not None else "unknown"
    logger.info(
        "%s user_id=%s command=%s",
        datetime.now().isoformat(timespec="seconds"),
        user_id,
        command,
    )


async def start(update, context):
    _log_command(update, "/start")
    await update.effective_message.reply_text(START)


async def hello(update, context):
    _log_command(update, "/hello")
    await update.effective_message.reply_text(HELLO)


async def help_command(update, context):
    _log_command(update, "/help")
    await update.effective_message.reply_text(HELP)


async def about(update, context):
    _log_command(update, "/about")
    await update.effective_message.reply_text(ABOUT)


async def fallback(update, context):
    """Reply to unknown commands and to any other text. Never chats."""
    message = update.effective_message
    text = (message.text or "").strip() if message is not None else ""

    if text.startswith("/"):
        command = text.split()[0].split("@")[0]
        _log_command(update, command)
        await message.reply_text(UNKNOWN_COMMAND)
    else:
        _log_command(update, "text")
        await message.reply_text(OTHER_TEXT)
