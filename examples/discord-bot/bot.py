"""Discord bot example: Free Fire lookup + code redeem via FF API PANEL.

Setup:
    pip install -r requirements.txt
    cp .env.example .env     # fill in the values, then export them
    python bot.py

Slash commands:
    /id <uid>               look up a Free Fire player
    /redeem <uid> <code>    redeem a Free Fire code (spends a real code!)

SECURITY: only Discord user IDs in ALLOWED_USER_IDS can use the bot, so
strangers cannot spend your balance. Redeem replies are ephemeral (only the
caller sees them) because they contain codes. Never commit your .env file.
"""
import asyncio
import json
import os
import sys

import discord
from discord import app_commands

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "python"))
from ff_api import FFApi  # noqa: E402

api = FFApi()
ALLOWED = {int(x) for x in os.environ.get("ALLOWED_USER_IDS", "").split(",") if x.strip()}

client = discord.Client(intents=discord.Intents.default())
tree = app_commands.CommandTree(client)


def pretty(data) -> str:
    return "```json\n" + json.dumps(data, indent=2, ensure_ascii=False)[:1800] + "\n```"


async def guard(interaction: discord.Interaction) -> bool:
    if interaction.user.id in ALLOWED:
        return True
    await interaction.response.send_message("Not authorized.", ephemeral=True)
    return False


@tree.command(name="id", description="Look up a Free Fire player by UID")
async def cmd_id(interaction: discord.Interaction, uid: str):
    if not await guard(interaction):
        return
    await interaction.response.defer(ephemeral=True)
    data = await asyncio.to_thread(api.lookup, uid)
    await interaction.followup.send(pretty(data), ephemeral=True)


@tree.command(name="redeem", description="Redeem a Free Fire code (spends a real code)")
async def cmd_redeem(interaction: discord.Interaction, uid: str, code: str):
    if not await guard(interaction):
        return
    await interaction.response.defer(ephemeral=True)
    status, data = await asyncio.to_thread(api.redeem, uid, code)
    await interaction.followup.send(f"HTTP {status}\n{pretty(data)}", ephemeral=True)


@client.event
async def on_ready():
    await tree.sync()
    print(f"Logged in as {client.user}")


if __name__ == "__main__":
    if not ALLOWED:
        sys.exit("Set ALLOWED_USER_IDS (comma-separated Discord user IDs).")
    client.run(os.environ["DISCORD_BOT_TOKEN"])
