"""
===============================
Telegram Bot - Jennifer Dev Bot
===============================

A Telegram bot developed with Python that allows users to chech 
real-time exchange rates and receive perzonalized greetings.

Author: JenniferP-dev
Technologies: Pyhton, python-telegram-bot, requests, dotenv

"""
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

from dotenv import load_dotenv
import os

import requests

# Load enviroment variables from .env file
load_dotenv()
TOKEN = os.getenv("TOKEN")

# Comando /start
async def start(update: Update, contect: ContextTypes.DEFAULT_TYPE):
    """
    Handales the /star command.
    Asks the user to select a language before showing the menu

    Args:
        update: Object containing information about the incoming commands.
        context: Context of the current conversation.
    """
    await update.message.reply_text(
        "🌐 Welcome! / ¡Bienvenido!\n\n"
        "Please select your language\n"
        "Por favor seleccione su idioma\n"
        "1️⃣ - English \n"
        "2️⃣ - Español \n"
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str):
    """
    Displays the main menu in the selected language.

    Args:
        update: Object containing information about the incoming commands.
        context: Context of the current conversation.
        lang: Selected language ('en' for English, 'es' for Spanish)
    """

    if lang == "en":
        await update.message.reply_text(
        " Hi! I am your Pyhton bot 🤖\n"
        "Please select an option\n"
        "1️⃣ - Show menu\n" 
        "2️⃣ - View commands\n"
        "3️⃣ - Receive a greeting👋\n"
        "4️⃣ - Check exchange rates💱"

        )
    else:
        await update.message.reply_text(
        "¡Hola! Soy tu bot de Python 🤖\n"      
        "Por favor seleccione una opción \n"
        "1️⃣ - Mostrar menu\n" 
        "2️⃣ - Ver comandos\n"
        "3️⃣ - Recibe un saludo personalizado 👋\n"
        "4️⃣ - Ver tipo de cambio 💱"

    )

# Command HELP
async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handles the /help command.
    Displays the full list of available commands.

    Args: 
        update: Object containing information about the incoming commands.
        context: Context of the current conversation.
    """
    await update.message.reply_text(
        "Comandos disponibles: \n"
        "1️⃣ - Start the bot -> Inicia el bot\n" 
        "2️⃣ - View commands -> Muestra esta ayuda\n"
        "3️⃣ - Receive a greeting -> Recibe un sludo personalizado 👋\n"
        "4️⃣ - Check exchange rates -> Ver tipo de cambio 💱"
    )

# Command 
async def welcome(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handles the /greet command.
    Retrieves the user´s Telegram name and sends a personalized greeting.

   Args: 
        update: Object containing information about the incoming commands.
        context: Context of the current conversation.
    """

    name = update.message.from_user.first_name
    await update.message.reply_text(f"¡Hola {name}! Encantado de conocerte. 😀\n")

# Comando Cambio
async def change(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handles the /exchange command
    Fetches real-time exchange rates from the ExchangeRate API based on the US Dollar (USD)

    Available currencies:
        - USD: US Dollar
        - EUR: Euro
        - MXN: Mexican Peso
        - COP: Colombian Peso
        - CRC: Costa Rican Colon

    Args:
        update: Object containing information about the incoming message.
        context: Context of the current conversation.
    """

    try:
        # Fetch exchange rates from API
        url = "https://api.exchangerate-api.com/v4/latest/USD"
        response = requests.get(url)
        data = response.json()

        # Extract exchange rates
        eur = data["rates"]["EUR"]
        usd = data["rates"]["USD"]
        mxn = data["rates"]["MXN"]
        cop = data["rates"]["COP"]
        crc = data["rates"]["CRC"]

        await update.message.reply_text(
            "🪙 Tipo de cambio  (base USD):\n\n"
            f"🇺🇸 USD: {usd}\n"
            f"🇪🇺 EUR: {eur}\n"
            f"🇲🇽 MXN: {mxn}\n"
            f"🇨🇴 COP: {cop}\n"
            f"🇨🇷 CRC: (colones): {crc}"
        )
    except:
        # Handle API failure
        await update.message.reply_text("Error al obtener el tipo de cambio")


# Responder mensajes normales
async def respond_r(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """
    Handles plain text message that are nor commands.
    Echoes the received message to confirm the bot is active.

   Args: 
        update: Object containing information about the incoming commands.
        context: Context of the current conversation.
    """
    entry = update.message.text.strip()
    if entry == "1" and context.user_data.get("lang") is None:
        context.user_data["lang"] = "en"
        await menu(update, context, "en")
    elif entry == "2" and context.user_data.get("lang") is None:
        context.user_data["lang"] = "es"
        await menu(update, context, "es")


    # English menu
    elif context.user_data.get("lang") == "en":
        if entry == "1":
            await menu(update, context, "en")
        elif entry == "2":
            await help(update, context)
        elif entry == "3":
            await welcome(update, context)
        elif entry == "4":
            await change(update, context)
        else:
            await update.message.reply_text(
                "I did not understand that 🤖\n"
                "Please type a number from the menu\n"
                "1️⃣ - Show menu\n" 
                "2️⃣ - View commands\n"
                "3️⃣ - Receive a greeting👋\n"
                "4️⃣ - Check exchange rates💱"
            )
    
    # Spanish menu
    elif context.user_data.get("lang") == "es":
        if entry == "1":
            await menu(update, context, "es")
        elif entry == "2":
            await help(update, context)
        elif entry == "3":
            await welcome(update, context)
        elif entry == "4":
            await change(update, context)
        else:
            await update.message.reply_text(
                "No entendí eso 🤖\n"
                "1️⃣ - Mostrar menu\n" 
                "2️⃣ - Ver comandos\n"
                "3️⃣ - Recibe un saludo personalizado 👋\n"
                "4️⃣ - Ver tipo de cambio 💱"
            )
    else:
        await update.message.reply_text(
            "🌐 Welcome! / ¡Bienvenido!\n\n"
            "Please select your language\n"
            "Por favor seleccione su idioma\n"
            "1️⃣ - English \n"
            "2️⃣ - Español \n"
        )

# Initialize the app with the bot token
app = ApplicationBuilder().token(TOKEN).build()

# Register command handlers
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("ayuda", help))
app.add_handler(CommandHandler("saludo", welcome))
app.add_handler(CommandHandler("cambio", change))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, respond_r))

print("Bot corriendo...")
app.run_polling()
