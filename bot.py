import telebot
from telebot import types
import json
import os
bot = telebot.TeleBot("TBOЙ_TOKEH")

ADMIN_ID = 5586926398

def save_order(name, phone):
    order = {"name": name, "phone": phone}
    if os.path.exists("orders.json"):
        with open("orders.json", "r", encoding="utf-8") as file:
            orders = json.load(file)
    else:
        orders = []  

        
    orders.append(order)
    with open("orders.json", "w", encoding="utf-8") as file:
        json.dump(orders, file, ensure_ascii=False, indent=4)
        
        
@bot.message_handler(commands=["myid"])
def get_my_id(message):
    bot.send_message(message.chat.id, f"Твой ID: {message.chat.id}")
    
            
@bot.message_handler(commands=["start"])
def start_message(message):
    markup = types.InlineKeyboardMarkup()
    btn_order = types.InlineKeyboardButton('Оставить заявку 📝', callback_data='order')
    markup.add(btn_order)
    
    bot.send_message(message.chat.id, 'Привет! Я бот для сборов разных заявок. Нажми на кнопку ниже:', reply_markup=markup)
    
@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    bot.answer_callback_query(call.id) # Убираем загрузку
    
    if call.data == 'order':

        msg = bot.send_message(call.message.chat.id, "Отлично! Как вас зовут?")
    
        bot.register_next_step_handler(msg, get_name)
def get_name(message):
    user_name = message.text
    msg = bot.send_message(message.chat.id, f"Приятно познакомиться, {user_name}! Теперь напишите ваш номер телефона:")
    bot.register_next_step_handler(msg, get_phone, user_name)

def get_phone(message, user_name):
    user_phone = message.text

    save_order(user_name, user_phone)

    bot.send_message(message.chat.id, f"Спасибо! Заявка принята:\nИмя: {user_name}\n телефон: {user_phone}")
    
    admin_text = f"НОВАЯ ЗАЯВКА!\nИмя:{user_name}\n телефон: {user_phone}"
    bot.send_message(ADMIN_ID, admin_text)


@bot.message_handler(content_types=['text'])
def echo_message(message):
    bot.send_message(message.chat.id, f"Я вас не понял. Напишите /start, чтобы начать.")    
print("Бот запущен и слушает...")
      
if __name__ == "__main__":
    bot.polling(non_stop=True) 