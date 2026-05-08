from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes


from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv("TOKEN")

# Comando /start
async def start(update: Update, contect: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "¡Hola! Soy tu bot de Python \n"
        "Estos son mis comandos: \n"
        "/start - Inicia el bot\n"
        "/ayuda - Ver comando\n"
        "/saludo - Recibe un saludo"
    )

# Comando /ayuda
async def ayuda(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Comandos disponibles: \n"
        "/start - Inicia el bot\n" 
        "/ayuda - Muestra esta ayuda\n"
        "/Saludo - Recibe un sludo personalizado"
    )

# Comando saludo
async def saludo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    nombre = update.message.from_user.first_name
    await update.message.reply_text(f"¡Hola {nombre}! Encantado de conocerte.")


# Responder mensajes normales
async def responder(update: Update, context: ContextTypes.DEFAULT_TYPE):
    texto = update.message.text
    await update.message.reply_text(
        f"Recibi tu mensaje: '{texto}' \n"
    )

# Inicia el bot
app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("ayuda", ayuda))
app.add_handler(CommandHandler("saludo", saludo))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, responder))

print("Bot corriendo...")
app.run_polling()
