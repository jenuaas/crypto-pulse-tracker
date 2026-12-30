import telebot
from telebot import types
from api import get_crypto_prices
from database import init_db, save_prices

TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
bot = telebot.TeleBot(TOKEN)
COINS = ["bitcoin", "ethereum", "solana", "the-open-network"]

def main_keyboard():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("📈 Живые курсы", "💰 Bitcoin")
    markup.add("💎 Ethereum", "⚡ Solana")
    return markup

@bot.message_handler(commands=["start"])
def send_welcome(message):
    init_db()
    bot.send_message(
        message.chat.id,
        "Привет! Я Crypto Pulse Bot 🚀\nВыбери действие на кнопках ниже:",
        reply_markup=main_keyboard()
    )

@bot.message_handler(func=lambda message: True)
def handle_buttons(message):
    text = message.text

    if text == "📈 Живые курсы":
        bot.send_message(message.chat.id, "⏳ Загружаю курсы с биржи...")
        data = get_crypto_prices(COINS)
        if data:
            save_prices(data)
            reply = "📊 *Актуальные курсы (USD):*\n\n"
            for coin in COINS:
                if coin in data:
                    price = data[coin]["usd"]
                    change = data[coin].get("usd_24h_change", 0)
                    emoji = "🟢" if change >= 0 else "🔴"
                    reply += f"{emoji} *{coin.upper()}*: `${price:,.2f}` ({change:+.2f}%)\n"
            bot.send_message(message.chat.id, reply, parse_mode="Markdown")
        else:
            bot.send_message(message.chat.id, "Ошибка связи с биржей. Попробуй позже.")

    elif text in ["💰 Bitcoin", "💎 Ethereum", "⚡ Solana"]:
        coin_map = {"💰 Bitcoin": "bitcoin", "💎 Ethereum": "ethereum", "⚡ Solana": "solana"}
        coin = coin_map[text]
        data = get_crypto_prices([coin])
        if data and coin in data:
            price = data[coin]["usd"]
            change = data[coin].get("usd_24h_change", 0)
            bot.send_message(
                message.chat.id,
                f"*{coin.upper()}*: `${price:,.2f}` (за 24ч: {change:+.2f}%)",
                parse_mode="Markdown"
            )
    else:
        bot.send_message(message.chat.id, "Используй кнопки внизу экрана 👇", reply_markup=main_keyboard())

print("Bot is running... Press Ctrl+C to stop.")
bot.infinity_polling()
