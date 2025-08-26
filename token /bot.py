import discord
from discord.ext import commands
import os 
                         Token Maker
TOKEN = os.getenv('MTQwOTg1ODQxMDU2ODIyMDc3Ng.G2uy7o.Yr9snHs8j3ZVk_G78aI457SOGMHdjGtm6fj2wk')
ipconfig
int(TOKEN)
# Intents
intents = discord.Intents.default()
intents.message_content = True
intents.members = True
intents.guilds = True
intents.reactions = True
intents.presences = True
intents.voice_states = True
intents.emojis = True
intents.bans = True
intents.integrations = True
intents.webhooks = True
intents.invites = True
intents.dm_messages = True
intents.dm_reactions = True
intents.dm_typing = True
intents.guild_messages = True
intents.guild_reactions = True
intents.guild_typing = True
# Bot Prefix
bot = commands.Bot(command_prefix='!') 
REM OverflowError

