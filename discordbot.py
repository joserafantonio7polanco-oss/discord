import discord
import random
import os

from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def spin(ctx):
    x = random.randint(1, 2)
    if x == 1:
      respuesta = ("felicidades te toco una moneda de oro")
    elif x == 2:
        respuesta = ("te toco la moneda de plata")
    await ctx.send(respuesta)

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def mem(ctx):
    imagenes = os.listdir("memes")
    foto = random.choice(imagenes)
    
    
    with open('memes/' + foto , 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def hi(ctx):
    with open("memes/hi.png", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file=picture)

@bot.command()
async def good_boy(ctx):
    with open("memes/goodboy.png", "rb") as f:
        picture = discord.File(f)
    await ctx.send(file=picture)





bot.run("")