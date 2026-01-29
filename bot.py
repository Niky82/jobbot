from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
import json

TOKEN = "8532964594:AAEgR4ZRO1dn46L678HoOeaGNrcIMA8tk_Q"
STRIPE_LINK = "https://buy.stripe.com/test_28E14f8mH9092w5eDa4ko00"

USERS_FILE = "users.json"

def load_users():
    try:
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    except:
        return {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["📧 Trimite email"], ["⭐ Devino Premium"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "Bun venit! 🤖\nTrimite emailul tău pentru a activa Premium după plată.",
        reply_markup=reply_markup
    )

async def handle_email(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip().lower()

    if "@" in text and "." in text:
        context.user_data["email"] = text
        await update.message.reply_text(f"Email salvat: {text}")
    else:
        await update.message.reply_text("Te rog trimite un email valid 📧")

async def premium_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Devino Premium aici:\n{STRIPE_LINK}")

async def check_premium(update: Update, context: ContextTypes.DEFAULT_TYPE):
    email = context.user_data.get("email")

    if not email:
        await update.message.reply_text("Trimite mai întâi emailul tău 📧")
        return

    users = load_users()

    if email in users and users[email].get("premium"):
        await update.message.reply_text("✅ Ești PREMIUM! Ai acces la joburi exclusive.")
    else:
        await update.message.reply_text("❌ Nu ai Premium încă. Apasă pe ⭐ Devino Premium.")

print("Botul pornește...")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("premium", check_premium))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_email))
app.add_handler(MessageHandler(filters.Regex("⭐ Devino Premium"), premium_link))

app.run_polling()