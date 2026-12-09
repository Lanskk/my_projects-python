import telebot
from telebot import types
import os
import json

bot = telebot.TeleBot("TBOЙ_TOKEH")

ADMIN_ID = 316742982

CAKES = {
    "cake_honey": {"name": "Медовик", "price": 2000},
    "cake_red": {"name": "Красный бархат", "price": 2500},
    "cake_choco": {"name": "Шоколадный мусс", "price": 3000},
    "cake_rasp": {"name": "Малиновый мусс", "price": 3200}
}

user_carts ={}

def save_bakery(bakery_data):
    if os.path.exists('bakery.json'):
        with open('bakery.json', 'r', encoding="utf-8") as file:
            bakers = json.load(file)
    else:
        bakers = []
        
    bakers.append(bakery_data)
    
    with open('bakery.json', 'w', encoding='utf-8') as file:
        json.dump(bakers, file, ensure_ascii=False, indent= 4)
     
     
@bot.message_handler(commands=['start'])
def start_message(main):
    markup = types.InlineKeyboardMarkup()
    musc_btn = types.InlineKeyboardButton('Мускутные', callback_data='Mousse')
    bisq_btn = types.InlineKeyboardButton('Бисквитные', callback_data='Biscuit')
    markup.add(musc_btn, bisq_btn)
    
    bot.send_message(main.chat.id, f'Здравстуйте, спасибо за выбор нашей пекарни! Что желаете?', reply_markup=markup)

#Обработка кнопок
@bot.callback_query_handler(func=lambda call:True)
def callback_inline(call):
    bot.answer_callback_query(call.id)
    user_id = call.message.chat.id
    if call.data == 'Mousse':
        markup=types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(f'{CAKES['cake_choco']["name"]} - {CAKES['cake_choco']["price"]}p', callback_data = "add_cake_choco"))
        markup.add(types.InlineKeyboardButton(f'{CAKES["cake_rasp"]["name"]} - {CAKES["cake_rasp"]["price"]}p', callback_data = "add_cake_rasp"))
        bot.send_message(user_id, f'Выберите торт:', reply_markup=markup)
    elif call.data == "Biscuit":
        markup=types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton(f'{CAKES["cake_honey"]["name"]} - {CAKES["cake_honey"]["price"]}p', callback_data= "add_cake_honey"))
        markup.add(types.InlineKeyboardButton(f'{CAKES["cake_red"]["name"]} - {CAKES["cake_red"]["price"]}p', callback_data= "add_cake_red"))
        bot.send_message(user_id, "Выберите торт:", reply_markup=markup)
        
    elif call.data.startswith('add_'):
        cake_key = call.data.replace('add_', '')
        cake_info = CAKES[cake_key]
        
        if user_id not in user_carts:
            user_carts[user_id] = []
        
        user_carts[user_id].append(cake_info)
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("Оформить заказ:", callback_data='checkout'))
        bot.send_message(call.message.chat.id, f'✅ {cake_info["name"]} - Успешно доавблен в корзину', reply_markup=markup)
        
    elif call.data == 'checkout':
        cart = user_carts.get(user_id, [])
        
        if not cart:
            bot.send_message(user_id, 'Ваша корзина пуста!')
            return
        
        bakery_data = {"cart": cart}
        
        msg = bot.send_message(user_id, 'Отличный выбор! Теперь введите ваше имя:')
        bot.register_next_step_handler(msg, get_name, bakery_data)
        
def get_name(main, bakery_data):
    bakery_data["user_name"] = main.text
    msg = bot.send_message(main.chat.id, "Теперь введите ваш адресс доставки:")
    bot.register_next_step_handler(msg, get_address, bakery_data)
def get_address(main, bakery_data):
    bakery_data["adress"] = main.text     
    save_bakery(bakery_data)
    
    cart_names = ", ".join([cake['name'] for cake in bakery_data['cart']])
    bot.send_message(main.chat.id, f'Ваша заявка одобренна! \nИмя: {bakery_data["user_name"]}\nAдpecc доставки:{bakery_data["adress"]}')
    admin_text = f"НОВЫЙ ЗАКАЗ!\nИмя: {bakery_data['user_name']}\nАдресс: {bakery_data["adress"]}\nТовары:{cart_names}"
    bot.send_message(ADMIN_ID, admin_text )

    
    
    
if __name__ == "__main__":
    print("Бот находится в работе...")
    bot.polling(non_stop=True)