import telebot
from telebot import types
import requests
import time

# Токени худро дар байни нохунакҳо гузоред
TOKEN = '8222647650:AAFpqi_NQBREVNAHKaAhpqvBJLlntwopYyI'
bot = telebot.TeleBot(TOKEN)

def get_rates():
    try:
        data = requests.get("https://api.exchangerate-api.com/v4/latest/USD", timeout=10).json()
        usd = data['rates']['TJS']
        rub = usd / data['rates']['RUB']
        cny = usd / data['rates']['CNY']
        return usd, rub, cny
    except:
        return 10.95, 0.115, 1.52

@bot.message_handler(commands=['start'])
def welcome(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("💰 Қурби асъор", "📦 Калкулятори бор")
    bot.send_message(message.chat.id, f"Салом {message.from_user.first_name}! Маблағро нависед ё тугмаро интихоб кунед:", reply_markup=markup)

@bot.message_handler(func=lambda m: True)
def main(message):
    usd_r, rub_r, cny_r = get_rates()
    
    try:
        val = float(message.text)
        text = (f"💵 Натиҷа барои {val}:\n\n"
                f"🇺🇸 {val} USD = {val*usd_r:.2f} Сомонӣ\n"
                f"🇷🇺 {val} RUB = {val*rub_r:.2f} Сомонӣ\n"
                f"🇨🇳 {val} CNY = {val*cny_r:.2f} Сомонӣ")
        bot.reply_to(message, text)
        return
    except ValueError:
        pass

    if message.text == "💰 Қурби асъор":
        bot.reply_to(message, f"💰 Қурби ҷорӣ:\n1$ = {usd_r:.2f} Сом\n1₽ = {rub_r:.4f} Сом\n1¥ = {cny_r:.2f} Сом")
    
    elif message.text == "📦 Калкулятори бор":
        bot.send_message(message.chat.id, "Вазн ва нархро бо фосила нависед\n(Масалан: 10 3.5)")
    
    elif len(message.text.split()) == 2:
        try:
            w, p = map(float, message.text.split())
            res_usd = w * p
            res_tjs = res_usd * usd_r
            bot.reply_to(message, f"📦 Натиҷа:\n💵 Маблағ: {res_usd:.2f} $\n🇹🇯 Сомонӣ: {res_tjs:.2f}")
        except:
            bot.reply_to(message, "Хато! Рақамҳоро бо фосила нависед (масалан: 12 4).")

if __name__ == '__main__':
    while True:
        try:
            bot.polling(none_stop=True, timeout=90)
        except Exception as e:
            time.sleep(5)
