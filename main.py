import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

BOT_PREFIX = "!"

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='W')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=BOT_PREFIX, intents=intents)

DEFAULT_VILLAGES = [
    "Takor","Kvol","Visibrot","Ov","Alebat","Kranirog","Hanekhky",
    "Bungaz","Usek","Qidnar","Omrotok","Doqa","Karakalat","Waltas","Lanthas","Rhesos",
    "Avalyps","Orthra","Morenia","Crios","Tarcutis","Zeocorys","Primessos","Alsasos",
    "Neocorys","Glenlithrig","Ormanfard","Llanoc Hen","Alantas","Andurn","Rodetan",
    "Ab Comer","Furbec","Druimmor","Arromance","Imlagh","Palisont"
]

villages = {}

def ensure_villages_populated(names):
    # Create an entry for each vaillage with 3 empty slots.
    for name in names:
        if name not in villages:
            villages[name]
            {
                "slots": [ {"clan": None} for _ in range(3) ]
            }

# populate on startup
ensure_villages_populated(DEFAULT_VILLAGES)

# Helper Utilities
def format_village_info(name):
    v = villages.get(name)
    if not v:
        return f"Unknown village '{name}'."
    lines = [f"**{name}** slots:"]
    for i, slot in enumerate(v["slots"], start=1):
        clan = slot["clan"] or "- empty -"
        lines.append(f" {i}.{clan}")
    return "\n".join(lines)
    


