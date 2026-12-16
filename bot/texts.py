"""All reply texts for the bot. Edit the bot's words in this file only."""

BOT_VERSION = "0.1.0"

# Reply to /start
START = "Welcome! I am a simple bot. Send /help to see what I can do."

# Reply to /hello
HELLO = "Hello! Nice to meet you."

# Reply to /help: one command per line, with a short description.
HELP = (
    "/start - Show the welcome message\n"
    "/hello - Say hello to the bot\n"
    "/help - Show this list of commands\n"
    "/about - Show what this bot is"
)

# Reply to /about: what the bot is, who made it, and the version.
ABOUT = (
    "I am a simple Telegram bot that replies to four commands.\n"
    "Made by: the bot owner (change this line in texts.py).\n"
    "Version: " + BOT_VERSION
)

# Reply to an unknown command, for example /foo
UNKNOWN_COMMAND = "I do not know that command. Send /help to see the commands I know."

# Reply to any other text
OTHER_TEXT = "I only reply to commands. Send /help to see the list."
