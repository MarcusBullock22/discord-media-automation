# Discord media automation

A small Discord bot that matches chat triggers to public Backblaze B2 folders. It caches each listing for 15 minutes, ignores other bots and selects a random image for the first matched trigger.

| Message | B2 folder |
| --- | --- |
| Meow | Meow |
| MeowMale | FemBoy |
| Uwu | uwu |


## Local run

From the repository root in a Python 3.11+ virtual environment:

```sh
python -m pip install -r requirements.txt
python bot.py
```

## Configuration

The Discord application needs Message Content Intent and permission to read and post in the selected channels. The bot uses these environment variables.

| Variable | Purpose |
| --- | --- |
| `DISCORD_TOKEN` | Discord bot authentication |
| `B2_KEY_ID` and `B2_APPLICATION_KEY` | Read-only credentials for the media bucket |
| `B2_BUCKET` | Bucket containing public images |

The bot responds while the process is running. Media URLs are public.
