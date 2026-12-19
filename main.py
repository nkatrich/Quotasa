from config import TOKEN, QUOTES_API
import telebot
import requests
from synteze import callspeech


bot = telebot.TeleBot(TOKEN, threaded=False)


def get_random_quote():
    response = requests.get(QUOTES_API)
    if response.status_code == 200:
        data = response.json()
        print(data)
        quote = data[0]
        return f"{quote['q']} — {quote['a']}"
    return "Не удалось получить цитату"


@bot.message_handler(commands=["start"])
def bot_start(msg):
    bot.reply_to(msg, "Привет! Присылается случайные цитаты и озвучивается их. Напиши /chore")


@bot.message_handler(commands=["chore"])
def bot_chore(msg):
    quote = get_random_quote()
    bot.send_message(msg.chat.id, quote)
    callspeech(quote)


bot.polling()
