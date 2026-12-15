import discord
from discord.ext import commands
from config import token
from logic import Pokemon

# Bot için yetkileri/intents ayarlama
intents = discord.Intents.default()
intents.messages = True
intents.message_content = True
intents.guilds = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
    print(f'Giriş yapıldı: {bot.user.name}')

# '!go' komutu
@bot.command()
async def go(ctx):
    author = ctx.author.name
    if author not in Pokemon.pokemons.keys():
        pokemon = Pokemon(author)
        await ctx.send(await pokemon.info())
        image_url = await pokemon.show_img()
        shiny_url = await pokemon.show_shiny()
        
        if image_url:
            embed = discord.Embed(title="Normal (Default) Görünüm")
            embed.set_image(url=image_url)
            await ctx.send(embed=embed)
        else:
            await ctx.send("Normal görüntü yüklenemedi!")

        if shiny_url:
            shiny_embed = discord.Embed(title="Parlak (Shiny) Görünüm")
            shiny_embed.set_image(url=shiny_url)
            await ctx.send(embed=shiny_embed) 
        else:
            await ctx.send("Shiny görüntü yüklenemedi!")
    else:
        await ctx.send("Zaten kendi Pokémonunuzu oluşturdunuz!")

# Yeni eklenen '!besle' komutu
@bot.command()
async def besle(ctx):
    author = ctx.author.name
    if author in Pokemon.pokemons.keys():
        pokemon = Pokemon.pokemons[author]
        await ctx.send(pokemon.feed())
    else:
        await ctx.send("Önce `!go` yazarak bir Pokémon oluşturmalısın!")

# Botun çalıştırılması
bot.run(token)
