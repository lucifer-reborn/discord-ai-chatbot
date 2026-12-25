import discord
from discord.ext import commands
import json
import os
import asyncio

with open("config/config.json") as f:
    config = json.load(f)

TOKEN = config["token"]
PREFIX = config["prefix"]

intents = discord.Intents.all()

async def get_prefix(bot, message):
    if not message.guild:
        return PREFIX
    try:
        with open("data/prefixes.json") as f:
            data = json.load(f)
    except:
        return PREFIX
    guild_prefixes = data.get(str(message.guild.id), [])
    return [PREFIX] + guild_prefixes

bot = commands.Bot(
    command_prefix=get_prefix,
    intents=intents,
    help_command=None
)

bot.config = config

loaded_cogs = {}  
async def load_all_cogs():
    if not os.path.exists("cogs"):
        return

    for root, dirs, files in os.walk("cogs"):
        for file in files:
            if not file.endswith(".py"):
                continue

            path = os.path.join(root, file)
            relative = os.path.relpath(path, start=".")
            relative = relative.replace("\\", "/")
            module = relative[:-3].replace("/", ".")

            try:
                await bot.load_extension(module)
                loaded_cogs[path] = module
                print(f"Loaded {module}")
                await asyncio.sleep(0.5)
            except commands.ExtensionAlreadyLoaded:
                pass
            except Exception as e:
                print(f"Failed to load {module}: {e}")

@bot.event
async def setup_hook():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists("data/prefixes.json"):
        with open("data/prefixes.json", "w") as f:
            json.dump({}, f, indent=4)

    await load_all_cogs()

@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Slash commands synced: {len(synced)}")
    except Exception as e:
        print(f"Slash sync error: {e}")
    print(f"Logged in as {bot.user}")
    print("Bot is ready")

@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.CommandNotFound):
        return
bot.run(TOKEN)