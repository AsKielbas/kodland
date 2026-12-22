import discord
import random
import os
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {bot.user}')
    channel = bot.get_channel(1574824413566738644)
    await channel.send("Komendy: -$porada, -$ciekawostka, -$recykling")


PORADY = [
    "Zgnieć plastikowe butelki przed wyrzuceniem - zajmą mniej miejsca w koszu.",
    "Nie myj słoików na błysk, wystarczy je opróżnić i spłukać. Oszczędzasz wodę!",
    "Zakrętki od butelek możesz zostawić na butelce - też są z plastiku.",
    "Pudełko po pizzy z tłustymi plamami nie nadaje się do papieru. Wyrzuć je do zmieszanych.",
    "Przed wyrzuceniem kartonu po mleku (kartonu na napoje) opróżnij go i zgnieć.",
    "Baterie nigdy nie wyrzucamy do zwykłego kosza - oddaj je do punktu zbiórki w sklepie lub szkole.",
    "Stare ubrania możesz oddać do kontenera na odzież albo komuś, kto je doceni.",
    "Zamiast jednorazowej torby weź na zakupy własną, wielorazową.",
    "Zużyte leki odnoś do apteki, nie wyrzucaj ich do kosza ani do toalety.",
    "Szkło wyrzucaj bez zakrętek i bez pokrywek.",
]

CIEKAWOSTKI = [
    "Butelka plastikowa rozkłada się w naturze nawet ok. 450 lat.",
    "Z 1 tony makulatury można zrobić ok. 900 kg nowego papieru.",
    "Szkło można przetwarzać w nieskończoność bez utraty jakości.",
    "Puszka aluminiowa po recyklingu może wrócić do sklepu jako nowa już po ok. 60 dniach.",
    "Recykling aluminium zużywa ok. 95% mniej energii niż produkcja z surowca.",
    "Z ok. 25 plastikowych butelek można zrobić jedną bluzę z polaru.",
]

@bot.command()
async def porada(ctx):
    """Losuje 1 poradę na temat recyklingu"""
    x = random.choice(PORADY)
    await ctx.send(x)

@bot.command()
async def ciekawostka(ctx):
    """Losuje 1 ciekawostkę na temat śmieci"""
    x = random.choice(CIEKAWOSTKI)
    await ctx.send(x)

@bot.command()
async def recykling(ctx):
    """Pokazuje obraz: co do czego się wrzuca"""
    with open(f'M2L2/recycle.jpg', 'rb') as f:
        picture = discord.File(f)
    await ctx.send(file=picture)


bot.run("blank")  
