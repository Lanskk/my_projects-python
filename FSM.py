import telebot
import requests
import json

bot = telebot.TeleBot("TBOЙ_TOKEН")
API = "dd5555957fd6870a8968daccfa00aac5"

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id, "Привет, рад тебя видеть! Напиши название города:")

@bot.message_handler(content_types=['text'])
def get_weather(message):
    city = message.text.strip().lower()
    res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API}&units=metric')
    data = json.loads(res.text)
    temp = data["main"]["temp"]
    bot.reply_to(message, f'Сейчас погода: {temp}')
    
    image = 'солнце.png' if temp > 5.0 else 'пасмурно.png'
    file = open('./' + image, 'rb')
    bot.send_photo(message.chat.id, file)
print("Бот находится в рабочем состоянии...") 
bot.polling(none_stop=True)
