import discord
import os
from datetime import time
from discord.ext import commands, tasks
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)
bot = commands.Bot(command_prefix='/', intents=intents)
@tasks.loop(hours=6
async def notificacion():
    channel = bot.get_channel(1532206035085951039)
    if channel:
        await channel.send('¡Buenos días! Aquí tienes un recordatorio para ayudarte a disminuir residuos contaminantes.')
@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')
    notificacion.start()
@bot.command()
async def Hola(ctx):
    await ctx.send('Hola, soy un bot diseñado para ayudarte a disminuir residuos contaminantes.')






bot.run("MTUyNDU5MzgyMDE5MTI5NzY0Nw.GXl8HG.E7C1KifeEuNrscNLNNm7oEOnO3Cp2qqkZwNZPc")