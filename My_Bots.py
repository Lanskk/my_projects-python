import telebot
import webbrowser
from telebot import types
import sqlite3
bot = telebot.TeleBot("TBOЙ_TOKEH")

@bot.message_handler(commands=['start'])
def start(info):
    conn = sqlite3.connect('Lans.sql')
    cur = conn.cursor()
    
    cur.execute('CREATE TABLE IF NOT EXISTS users (id int auto_increment primary key, name varchar(50), pass varchar(50))')
    conn.commit()
    cur.close()
    conn.close()
    
    bot.send_message(info.chat.id, f"Привет, сейчас тебя зарегистрируем! Введите ваше имя")
    bot.register_next_step_handler(info, user_name)
def user_name(info):
    pass
@bot.message_handler(commands=['start'])
def start(info):
    markup = types.ReplyKeyboardMarkup()
    btn1 = types.KeyboardButton('Перейти на сайт')
    markup.row(btn1)
    btn2 = types.KeyboardButton('Связь co мной')
    btn3 = types.KeyboardButton('/help')
    markup.row(btn2, btn3)
    bot.send_message(info.chat.id, 'Выбери', reply_markup=markup) 
    
    bot.register_next_step_handler(info, on_click)
def on_click(info):
    if info.text == 'Перейти на сайт':
        bot.send_message(info.chat.id, 'Website is open')
    elif info.text == 'Связь co мной':
        bot.send_message(info.chat.id,'@wpm777')
    elif info.text == '/help':
        bot.send_message(info.chat.id, '/help')
@bot.message_handler(commands=["site", "website"])
def site(info):
    webbrowser.open("https://itproger.com")
    
@bot.message_handler(commands=["site", "website"])
def website(info):
    webbrowser.open("https://itproger.com")
    
@bot.message_handler(commands=['start', 'hello', 'go'])
def main(info):
    bot.send_message(info.chat.id, f'Привет, это мой первый бот. Используй /help для дальнейших действий')
    
 
    
@bot.message_handler(commands=['help'])
def main(info):
    bot.send_message(info.chat.id, '<b>Help informations:</b>\n/aboutme - информация про меня.\n/myprojects - мои законченные проекты.\n/function - весь функционал бота\n/myservices - мои услуги\n/price - цена на мои услуги',  parse_mode='html')
    #В будущем создать вместо обычной информации, форматированную ссылку на мой сайт визитку
@bot.message_handler(commands=['aboutme'])
def aboutme(info):
    bot.reply_to(info,f'я Python-разработчик Lanskoy, мне 16 лет. Занимаюсь созданием:\nTelegram-боты\nweb-сайты\nscripts и parsers\сайт-визитка\n также выполню любое приложение, скрипт, парсер, сайт и бот,  именно c таким функционалом и задачей, который необходим  именно вам' )


@bot.message_handler(commands=['myservices'])
def  myservices(info):
    bot.reply_to(info, f'Я предоставляю вам:\n Менторство\n Рассказываю основы - подсказываю как лучше учиться и c чего начинать\n Создаю Telegram-ботов\n Делаю сайт-визитку\n Создаю веб-приложение\n Остальная информация в личные сообщения')
@bot.message_handler(commands=['price'])
def price(info):
    bot.reply_to(info, f'Менторство - 1500p\nПoлный гайд - 750p\nTelegram-бот - 1000-5000p\nCaйт-визитка - 2000p+\nWeb-приложение - 3000p+\nOcнoвнaя информация обговаривается co мной в личных сообщениях')
@bot.message_handler(commands=['functional'])
def information(info):
    if info.text.lower() == 'привет':
        bot.send_message(info.chat.id, f'привет! {info.from_user.first_name} {info.from_user.last_name}')
    elif info.text.lower() == 'id':
        bot.reply_to(info, f"ID: {info.from_user.id}") 

@bot.message_handler(content_types=['photo', 'audio', 'video'])
def get_photo(info):
    markup = types.InlineKeyboardMarkup()
    #markup.add(types.InlineKeyboardMarkup('перейти на сайт', url="https://google.com"))
    #markup.add(types.InlineKeyboardMarkup('Удалить фото', callback_data ='delete'))
    #markup.add(types.InlineKeyboardMarkup('Редактировать текст', callback_data='edit'))
    btn1 = types.InlineKeyboardButton('Перейти на сайт', url="https://google.com")
    markup.row(btn1)
    btn2 = types.InlineKeyboardButton('Удалить фото', callback_data='delete')
    btn3 = types.InlineKeyboardButton('Редактировать текст', callback_data='edit')
    markup.row(btn2, btn3)
    bot.reply_to(info, "Я пока что не умею распознавать фото-контент!", reply_markup=markup)


@bot.callback_query_handler(func=lambda callback: True)
def callback_info(callback):
    if callback.data == 'delete':
       bot.delete_message(callback.info.chat.id, callback.info.info_id - 1)
    elif callback.data == 'edit':
        bot.edit_info.text('Edit_text', callback.info.chat.id, callback.info.info_id )
bot.polling(none_stop=True)