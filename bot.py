import discord
from discord.ext import commands 
from discord import app_commands
from dotenv import load_dotenv
import os 

load_dotenv()

DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

intents = discord.Intents.default()

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f"logged in as {bot.user}")
    synced = await bot.tree.sync()

@bot.tree.command(name = "create_channel", description = "Creates a new text channel")

@app_commands.describe(name="Name of the channel to be created")

@app_commands.choices(channel_type=[
     app_commands.Choice(name="Text", value="text"),
    app_commands.Choice(name="Voice", value="voice"),
])

async def create_channel(interaction: discord.Interaction , name:str, channel_type: app_commands.Choice[str]):
      await interaction.response.defer()
      guild = interaction.guild

      if channel_type.value == "text":
        channel = await guild.create_text_channel(name)
      elif channel_type.value == "voice":
        channel = await guild.create_voice_channel(name)
      await interaction.followup.send(f"Created channel: {channel.name}")     

bot.run(DISCORD_TOKEN)