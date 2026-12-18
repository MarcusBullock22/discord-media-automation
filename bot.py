"""Respond to the original chat triggers with a random public B2 image."""

import asyncio
import os
import random
import re
import time

import discord
from b2sdk.v1 import B2Api, InMemoryAccountInfo

TRIGGERS = {"meow": "Meow", "meowmale": "FemBoy", "uwu": "uwu"}
PATTERN = re.compile(r"\b(meowmale|meow|uwu)\b", re.I)


def main():
    storage = B2Api(InMemoryAccountInfo())
    storage.authorize_account(
        "production", os.environ["B2_KEY_ID"], os.environ["B2_APPLICATION_KEY"]
    )
    name = os.environ["B2_BUCKET"]
    bucket = storage.get_bucket_by_name(name)
    intents = discord.Intents.default()
    intents.message_content = True
    bot = discord.Client(intents=intents)
    cache = {}
    lock = asyncio.Lock()

    def listing(folder):
        return [
            f.file_name
            for f, _ in bucket.ls(folder_to_list=folder)
            if f is not None
            and f.file_name.lower().endswith((".jpg", ".jpeg", ".png", ".gif", ".webp"))
        ]

    @bot.event
    async def on_message(message):
        if message.author.bot:
            return
        match = PATTERN.search(message.content)
        if not match:
            return
        folder = TRIGGERS[match.group().lower()]
        async with lock:
            expiry, images = cache.get(folder, (0, []))
            if time.monotonic() >= expiry:
                images = await asyncio.to_thread(listing, folder)
                cache[folder] = (time.monotonic() + 900, images)
        url = (
            storage.get_download_url_for_file_name(name, random.choice(images))
            if images
            else "No images found."
        )
        await message.channel.send(url)

    bot.run(os.environ["DISCORD_TOKEN"])


if __name__ == "__main__":
    main()
