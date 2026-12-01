import telebot

bot = telebot.TeleBot('')
ADMIN_ID = 316742982 # Вставь свой ID

# Здесь мы будем хранить связку: ID сообщения у админа -> ID пользователя
# Например: {555: 123456} (сообщение 555 пришло от пользователя 123456)
user_messages_map = {}

@bot.message_handler(commands=['start'])
def start_message(message):
    if message.chat.id == ADMIN_ID:
        bot.send_message(ADMIN_ID, "Привет, Админ! Ты будешь получать здесь анонимные сообщения.")
    else:
        bot.send_message(message.chat.id, "Привет! Напиши мне любой вопрос или жалобу, и я передам это начальству анонимно.")

# Ловим все текстовые сообщения
@bot.message_handler(content_types=['text'])
def handle_text(message):
    user_id = message.chat.id
    
    # Если пишет НЕ админ (то есть обычный пользователь)
    if user_id != ADMIN_ID:
        # Отправляем сообщение админу (без указания, кто это)
        admin_msg = bot.send_message(ADMIN_ID, f"🔔 Анонимное сообщение:\n\n{message.text}")
        
        # Сохраняем в словарь ID сообщения у админа -> ID реального пользователя
        # Это нужно, чтобы потом знать, кому переслать ответ
        user_messages_map[admin_msg.message_id] = user_id
        
        bot.send_message(user_id, "Ваше сообщение отправлено анонимно.")
        
    # Если пишет АДМИН
    else:
        # Проверяем, что админ нажал "Ответить" (есть объект reply_to_message)
        if message.reply_to_message:
            # Достаем ID сообщения, на которое отвечает админ
            original_msg_id = message.reply_to_message.message_id
            
            # Ищем в нашем словаре, какому пользователю принадлежало это сообщение
            target_user_id = user_messages_map.get(original_msg_id)
            
            if target_user_id:
                # Отправляем ответ анониму
                bot.send_message(target_user_id, f"Ответ от администрации:\n\n{message.text}")
                bot.send_message(ADMIN_ID, "✅ Ответ отправлен пользователю.")
            else:
                bot.send_message(ADMIN_ID, "❌ Ошибка: не могу найти, кому отправить этот ответ (возможно, бот перезапускался).")
        else:
            bot.send_message(ADMIN_ID, "Чтобы ответить пользователю, нажми на сообщение с заявкой и выбери 'Ответить'.")

print("Анонимный бот запущен...")
bot.polling(non_stop=True)