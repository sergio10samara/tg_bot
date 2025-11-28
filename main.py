import telebot
from bot_logic import gen_pass
import random
import os
# Замени 'TOKEN' на токен твоего бота
# Этот токен ты получаешь от BotFather, чтобы бот мог работать
bot = telebot.TeleBot("8595379430:AAG78LSLTJxiZ_yRVPeAXj4G3feC-Jp1HQk")

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Привет! Я твой Telegram бот. Напиши что-нибудь!")

@bot.message_handler(commands=['hello'])
def send_hello(message):
    bot.reply_to(message, "Привет! Как дела?")

@bot.message_handler(commands=['bye'])
def send_bye(message):
    bot.reply_to(message, "Пока! Удачи!")

@bot.message_handler(commands=['gen'])
def send_passvord(message):
    bot.reply_to(message, gen_pass(10))

@bot.message_handler(commands=['info', 'help'])
def on_info(message):
    bot.reply_to(message,['wrong_chat'])


@bot.message_handler(commands=['mem'])
def send_mem(message):
    img = random.choice(os.listdir('images'))
    with open(f'images/{img}', 'rb') as f:  
        bot.send_photo(message.chat.id, f) 

@bot.message_handler(commands=['animals'])
def send_animals(message):
    img = random.choice(os.listdir('images2'))
    with open(f'images2/{img}', 'rb') as f:  
        bot.send_photo(message.chat.id, f) 

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
 

bot.polling()


bot.polling()
