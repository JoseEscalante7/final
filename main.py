import discord
from discord.ext import commands
import random
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'Tu bot {bot.user} está en línea y listo para ayudar al planeta!')

# Lista de datos sobre problemas ambientales
datos_ambientales = [
    'El cambio climático es causado principalmente por el exceso de gases de efecto invernadero como el CO2.',
    'Cada año, 8 millones de toneladas de plástico terminan en nuestros océanos.',
    'La deforestación destruye el hábitat de miles de especies y acelera el calentamiento global.',
    'La contaminación del aire es responsable de millones de muertes prematuras cada año en el mundo.',
    'El desperdicio de alimentos genera metano, un gas de efecto invernadero mucho más potente que el CO2.',
    'La moda rápida (fast fashion) es una de las industrias que más agua consume y contamina.'
]

# Lista de consejos para cuidar el medio ambiente
consejos_cuidado = [
    'Aplica la regla de las 3R: Reducir, Reutilizar y Reciclar.',
    'Desconecta los aparatos eléctricos que no estés usando para evitar el "consumo vampiro".',
    'Utiliza bolsas de tela en lugar de bolsas de plástico desechables.',
    'Dúchate en menos de 5 minutos para ahorrar cientos de litros de agua al mes.',
    'Opta por medios de transporte sostenibles como la bicicleta o el transporte público.',
    'Planta árboles nativos en tu comunidad para ayudar a recuperar la biodiversidad local.',
    'Evita el uso de aerosoles que dañen la capa de ozono.',
    'Compra productos locales para reducir la huella de carbono del transporte.'
]

@bot.command()
async def dato(ctx):
    await ctx.send(random.choice(datos_ambientales))

@bot.command()
async def consejo(ctx):
    await ctx.send(f'🌱 Un consejo para ti: {random.choice(consejos_cuidado)}')





from openai import OpenAI

# Configuración de OpenAI
client_ai = OpenAI(api_key="TU_API_KEY_AQUÍ")

# Configuración de Discord (Intents)
intents = discord.Intents.default()
intents.message_content = True  # Necesario para leer el contenido de los mensajes
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Bot conectado como {bot.user}')

@bot.command()
async def chat(ctx, *, mensaje):
    """Comando para hablar con la IA"""
    try:
        # Llamada a la API de ChatGPT (Modelo gpt-4o o gpt-3.5-turbo)
        response = client_ai.chat.completions.create(
            model="gpt-4o", 
            messages=[
                {"role": "system", "content": "Eres un asistente útil en un servidor de Discord."},
                {"role": "user", "content": mensaje}
            ]
        )
        
        respuesta_ia = response.choices[0].message.content
        await ctx.send(respuesta_ia)

    except Exception as e:
        await ctx.send(f"Hubo un error: {e}")

# Ejecutar el bot



