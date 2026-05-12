import discord
import random
from discord.ext import commands


intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='#', intents=intents)


@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')


@bot.command()
async def como_reciclo(ctx):
    await ctx.send("Reciclar es separar la basura para reutilizar materiales ♻️"

"🟦 Papel y cartón"

"🟨 Plástico y latas"

"🟩 Vidrio"

"🟫 Orgánico (comida)"

"Límpialos y llévalos a un punto de reciclaje.")

@bot.command()
async def con_que_reciclo(ctx):
    await ctx.send("Para reciclar necesitas cosas básicas:"

"🗑️ Zafacones o cajas para separar (papel, plástico, vidrio)."

"🧼 Agua para enjuagar envases."

"🛍️ Fundas reutilizables para llevarlos al centro de reciclaje."

"Eso es todo 👍♻️")


residuos = {
    "plastico": "♻️ Reciclable",
    "papel": "♻️ Reciclable",
    "carton": "♻️ Reciclable",
    "vidrio": "♻️ Reciclable",
    "lata": "♻️ Reciclable",
    "banana": "🌱 Orgánico",
    "manzana": "🌱 Orgánico",
    "restos de comida": "🌱 Orgánico",
    "pañal": "🗑️ Basura",
    "colilla": "🗑️ Basura",
    "papel higienico": "🗑️ Basura",
    "tela": "♻️ Reciclable",
    "baterias": "🗑️ Basura",
}


@bot.command()
async def residuo(ctx, *, nombre):
    nombre = nombre.lower()
    if nombre in residuos:
        await ctx.send(f"🔍 **{nombre}** → {residuos[nombre]}")
    else:
        await ctx.send(
            f"🤔 No sé qué hacer con **{nombre}**.\n"
            "Pregunta a un experto o revisa normas locales."
        )



manualidades = [
    "🪴 Macetas con botellas plásticas:Corta la botella, decórala y úsala para plantas.",
    "Portalápices con latas:Lava la lata y píntala.",
    "Alcancía con botella:Haz una ranura arriba y decórala.",
    "Organizador con cajas de cartón:Únelas y forra con papel.",
    "Cuadros con tapas:Pega tapas de botellas formando dibujos."
]


@bot.command()
async def manualidad_aleatoria(ctx):
    manualidad = random.choice(manualidades)
    await ctx.send(manualidad)
    
    





bot.run("")