import telebot
from telebot import types
import json
import os

# ВСТАВЬ СВОЙ ТОКЕН
bot = telebot.TeleBot('TBOЙ_TOKEH')
# ВСТАВЬ СВОЙ ID
ADMIN_ID = 316742982 

# Функция сохранения заявки
def save_other(other_data):
    # Если файла нет, создаем пустой список
    if os.path.exists("salon_orders.json"):
        with open("salon_orders.json", "r", encoding="utf-8") as file:
            others = json.load(file)
    else:
        others = []
        
    others.append(other_data)
    
    with open("salon_orders.json", "w", encoding="utf-8") as file:
        json.dump(others, file, ensure_ascii=False, indent=4)

# --- КОМАНДА СТАРТ ---
@bot.message_handler(commands=['start'])
def start_message(message):
    markup = types.InlineKeyboardMarkup()
    btn_book = types.InlineKeyboardButton('Записаться 📅', callback_data='book')
    markup.add(btn_book)
    
    bot.send_message(
        message.chat.id, 
        'Привет! Добро пожаловать в наш салон красоты. Нажми на кнопку ниже, чтобы записаться.', 
        reply_markup=markup
    )

# --- ОБРАБОТКА КНОПОК ---
@bot.callback_query_handler(func=lambda call: True)
def callback_inline(call):
    bot.answer_callback_query(call.id)
    
    # Если нажали "Записаться", показываем выбор услуг
    if call.data == 'book':
        markup = types.InlineKeyboardMarkup()
        btn_manicure = types.InlineKeyboardButton('Маникюр 💅', callback_data='srv_manicure')
        btn_pedicure = types.InlineKeyboardButton('Педикюр 🦶', callback_data='srv_pedicure')
        btn_other = types.InlineKeyboardButton('Другое ✨', callback_data='srv_other')
        
        markup.add(btn_manicure, btn_pedicure)
        markup.add(btn_other)
        
        bot.send_message(call.message.chat.id, 'Выберите услугу:', reply_markup=markup)
        
    # Если выбрали конкретную услугу
    elif call.data.startswith('srv_'):
        # Достаем название услуги (отрезаем 'srv_')
        service_code = call.data.replace('srv_', '')
        services = {
            'manicure': 'Маникюр',
            'pedicure': 'Педикюр',
            'other': 'Другое'
        }
        service_name = services.get(service_code, 'Неизвестно')
        
        # Создаем словарь (корзину), куда будем собирать данные
        other_data = {"service": service_name}
        
        msg = bot.send_message(call.message.chat.id, f'Вы выбрали: {service_name}.\n\nКак вас зовут?')
        # Передаем order_data в следующую функцию, чтобы не потерять услугу
        bot.register_next_step_handler(msg, get_name, other_data)

# --- ШАГ 1: ИМЯ ---
def get_name(message, other_data):
    other_data["name"] = message.text
    msg = bot.send_message(message.chat.id, 'Отлично! Теперь напишите ваш номер телефона:')
    bot.register_next_step_handler(msg, get_phone, other_data)

# --- ШАГ 2: ТЕЛЕФОН ---
def get_phone(message, other_data):
    other_data["phone"] = message.text
    msg = bot.send_message(message.chat.id, 'И последнее: на какую дату и время вам удобно записаться?')
    bot.register_next_step_handler(msg, get_date, other_data)

# --- ШАГ 3: ДАТА И ФИНАЛ ---
def get_date(message, other_data):
    other_data["date"] = message.text
    
    # Сохраняем в файл
    save_other(other_data)
    
    # Отвечаем клиенту
    bot.send_message(
        message.chat.id, 
        f"✅ Вы успешно записаны!\n\nУслуга: {other_data['service']}\nИмя: {other_data['name']}\nДата: {other_data['date']}\n\nМы свяжемся с вами для подтверждения."
    )
    
    # Отправляем уведомление тебе (Админу)
    admin_text = (
        f"🔔 НОВАЯ ЗАПИСЬ!\n"
        f"Услуга: {other_data['service']}\n"
        f"Имя: {other_data['name']}\n"
        f"Телефон: {other_data['phone']}\n"
        f"Дата: {other_data['date']}"
    )
    bot.send_message(ADMIN_ID, admin_text)

if __name__ == "__main__":
    print("Салон-бот запущен...")
    bot.polling(non_stop=True) 

    