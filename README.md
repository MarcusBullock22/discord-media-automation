# Discord media automation

A small Discord bot that matches chat triggers to public Backblaze B2 folders. It caches each listing for 15 minutes, ignores other bots and selects a random image for the first matched trigger.

| Message | B2 folder |
| --- | --- |
| Meow | Meow |
| MeowMale | FemBoy |
| Uwu | uwu |

Use Python 3.11+ and run `python -m pip install -r requirements.txt`. Enable the message content intent for the Discord application. Grant only the channel permissions it needs. Supply DISCORD_TOKEN, B2_KEY_ID, B2_APPLICATION_KEY and B2_BUCKET in the process environment. Use a read-only bucket key and only media intended for public sharing. Start with `python bot.py`.
