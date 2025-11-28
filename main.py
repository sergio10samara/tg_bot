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

@bot.message_handler(commands=['ecology'])
def on_eco(message):
    bot.reply_to(message,['привет, здесь ты узнаешь сколько разлагаются бытовые предметы'])

@bot.message_handler(commands=['meal'])
def on_meal(message):
    bot.reply_to(message,['Пищевые отходы — разланаются от  2 до 4 недель. Исключением является апельсиновая кожура: на её переработку окружающей среде требуется гораздо больше времени — от 4 до 6 месяцев.'])

@bot.message_handler(commands=['paper'])
def on_pap(message):
    bot.reply_to(message,['Бумага и печатная продукция — обычная бумага и картон разлагаются за 1–2 месяца, а книгам или печатной продукции может потребоваться до двух лет. Дольше всего длится процесс переработки красивых глянцевых журналов: на их уничтожение природа затратит около 5 лет.'])


@bot.message_handler(commands=['clothes'])
def on_clo(message):
    bot.reply_to(message,['Одежда и обувь — остатки одежды из хлопка, льна, бамбукового волокна или вискозы полностью переработаются под воздействием влаги и микроорганизмов за 3 года. При этом шерстяные изделия менее устойчивы, и для их разложения понадобится не более 1 года. А вот для того, чтобы переработать одежду из синтетических материалов и старую обувь, нужно около 50 лет.'])

@bot.message_handler(commands=['chewinggum'])
def on_chewinggum(message):
    bot.reply_to(message,['Жевательная резинка — брошенная на землю жевательная резинка исчезнет только через 30 лет. Причём в этот срок укладываются только территории с тёплым тропическим климатом, где процессы разложения длятся круглый год.'])

@bot.message_handler(commands=['bottle'])
def on_bottle(message):
    bot.reply_to(message,['Пластиковые бутылки — разлагаются от 450 до 1000 лет, в зависимости от климата и состава пластика.'])

@bot.message_handler(commands=['glass'])
def on_glass(message):
    bot.reply_to(message,['Стекло — срок его разложения в природе может превышать 1000 лет.'])


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)
 

bot.polling()
