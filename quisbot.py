import telebot
from telebot import types

bot = telebot.TeleBot('TBOЙ_TOKEN')

# Словарь с вопросами
# Вопросы храним в виде списка словарей
QUESTIONS = [
    {"text": "Какой язык мы учим?", "options": ["Java", "Python", "C++"], "correct": 1},
    {"text": "Сколько будет 2 + 2?", "options": ["3", "4", "5"], "correct": 1},
    {"text": "Какой фреймворк мы используем для веба?", "options": ["Django", "Flask", "React"], "correct": 1}
]

# Словарь для хранения текущего вопроса и очков пользователей
# Формат: {user_id: {"current_q": 0, "score": 0}}
user_data = {}

@bot.message_handler(commands=['start'])
def start_quiz(message):
    user_id = message.chat.id
    # Обнуляем прогресс при старте
    user_data[user_id] = {"current_q": 0, "score": 0}
    
    bot.send_message(user_id, "Привет! Давай проверим твои знания. Поехали!")
    send_question(user_id)

# Функция, которая отправляет текущий вопрос
def send_question(user_id):
    q_index = user_data[user_id]["current_q"]
    
    # Если вопросы закончились, показываем результат
    if q_index >= len(QUESTIONS):
        score = user_data[user_id]["score"]
        bot.send_message(user_id, f"Квиз окончен! Твой результат: {score} из {len(QUESTIONS)}")
        return
    
    question = QUESTIONS[q_index]
    
    markup = types.InlineKeyboardMarkup()
    # Создаем кнопки для каждого варианта ответа
    for i, option in enumerate(question["options"]):
        # В callback_data передаем индекс вопроса и индекс ответа (например, "ans_0_1")
        btn = types.InlineKeyboardButton(option, callback_data=f"ans_{q_index}_{i}")
        markup.add(btn)
        
    bot.send_message(user_id, question["text"], reply_markup=markup)

# Обработка нажатий на кнопки с ответами
@bot.callback_query_handler(func=lambda call: call.data.startswith('ans_'))
def check_answer(call):
    bot.answer_callback_query(call.id)
    user_id = call.message.chat.id
    
    # Достаем индексы из callback_data
    parts = call.data.split('_')
    q_index = int(parts[1])
    ans_index = int(parts[2])
    
    # Проверяем правильность
    correct_index = QUESTIONS[q_index]["correct"]
    if ans_index == correct_index:
        bot.send_message(user_id, "✅ Верно!")
        user_data[user_id]["score"] += 1
    else:
        bot.send_message(user_id, "❌ Неверно!")
        
    # Переходим к следующему вопросу
    user_data[user_id]["current_q"] += 1
    send_question(user_id)

print("Квиз-бот запущен...")
bot.polling(non_stop=True)