import discord
import random
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')

@bot.event
async def on_message_edit(before, after):
    before_content = before.content
    kanal = before.channel
    await kanal.send("Wiadomosc zostala zedytowania")
    await kanal.send("Przed edycja:" + before_content)

@bot.command()
async def eightball(ctx):
    await ctx.send(random.choice(['tak', 'nie', 'moze']))


@bot.command()
async def hello(ctx):
    await ctx.send(f'Cześć, jestem bot{bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

@bot.command()
async def flip(ctx):
    await ctx.send(random.choice(["heads", "tails"]))

@bot.command()
async def dice(ctx):
    await ctx.send(random.choice(['1', '2', '3', '4', '5', '6']))

bot.run("NotForDogSausage")
