import asyncio
import random
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command

# Конфигурация бота
BOT_TOKEN = "8759659630:AAFRYPn7x8WHwrEoOyKhaNR3MmpgYwh4q0E"

# База вопросов по темам
TESTS = {
    "north": {
        "name": "Народы Севера",
        "questions": [
            {"text": "Как называется жилище кочевников из шкур и жердей?", "options": ["Чум", "Яранга", "Вигвам", "Юрта"], "correct": 0, "explanation": "Чум — коническое жилище народов Севера."},
            {"text": "Что такое яранга?", "options": ["Лодка", "Жилище чукчей и эскимосов", "Оружие", "Инструмент"], "correct": 1, "explanation": "Яранга — переносное жилище народов Чукотки."},
            {"text": "Какой промысел основной у народов Севера?", "options": ["Оленеводство", "Виноделие", "Шелководство", "Пчеловодство"], "correct": 0, "explanation": "Оленеводство — традиционный промысел Севера."},
            {"text": "Как зовут верховное божество у ненцев?", "options": ["Нум", "Перун", "Зевс", "Тор"], "correct": 0, "explanation": "Нум — верховное божество в мифологии ненцев."}
        ]
    },
    "turkic": {
        "name": "Тюркские народы",
        "questions": [
            {"text": "Какой праздник отмечается тюркскими народами в день весеннего равноденствия?", "options": ["Сабантуй", "Наурыз", "Масленица", "Иван Купала"], "correct": 1, "explanation": "Наурыз — праздник весеннего равноденствия."},
            {"text": "Что такое Сабантуй?", "options": ["Праздник окончания весенних полевых работ", "Свадебный обряд", "Ритуал охоты", "Зимний фестиваль"], "correct": 0, "explanation": "Сабантуй традиционно посвящён завершению весенних работ."},
            {"text": "Какой из перечисленных языков относится к тюркской группе?", "options": ["Татарский", "Коми", "Русский", "Удмуртский"], "correct": 0, "explanation": "Татарский язык входит в тюркскую языковую семью."},
            {"text": "Что такое юрта?", "options": ["Традиционное жилище кочевников", "Ритуальная лодка", "Боевое знамя", "Национальный музыкальный инструмент"], "correct": 0, "explanation": "Юрта — переносное каркасное жилище кочевых народов."}
        ]
    },
    "caucasus": {
        "name": "Народы Кавказа",
        "questions": [
            {"text": "Как называется традиционный мужской головной убор на Кавказе?", "options": ["Тюбетейка", "Папаха", "Малахай", "Ермолка"], "correct": 1, "explanation": "Папаха — высокий головной убор из меха или войлока."},
            {"text": "Какой музыкальный инструмент характерен для народов Кавказа?", "options": ["Балалайка", "Пандури", "Домбра", "Ковыл"], "correct": 1, "explanation": "Пандури — струнный щипковый инструмент, распространённый на Кавказе."},
            {"text": "Что такое лезгинка?", "options": ["Народный танец", "Вид национальной борьбы", "Ритуальное блюдо", "Традиционный узор на коврах"], "correct": 0, "explanation": "Лезгинка — парный народный танец народов Кавказа."},
            {"text": "Какой язык относится к нахско-дагестанской группе?", "options": ["Чеченский", "Адыгейский", "Осетинский", "Кабардинский"], "correct": 0, "explanation": "Чеченский язык входит в нахскую ветвь нахско-дагестанской семьи."}
        ]
    },
    "finno": {
        "name": "Финно-угорские народы",
        "questions": [
            {"text": "Какой из перечисленных языков относится к финно-угорской группе?", "options": ["Коми", "Татарский", "Русский", "Якутский"], "correct": 0, "explanation": "Коми язык относится к пермской ветви финно-угорской семьи."},
            {"text": "Где исторически проживают удмурты?", "options": ["Приуралье", "Северный Кавказ", "Западная Сибирь", "Крымский полуостров"], "correct": 0, "explanation": "Удмуртская Республика расположена в Предуралье."},
            {"text": "Как называется традиционный праздник цветов у марийцев?", "options": ["Пеледыш пайрем", "Сабантуй", "Наурыз", "Масленица"], "correct": 0, "explanation": "Пеледыш пайрем — летний национальный праздник марийцев."},
            {"text": "Какой материал традиционно использовался для изготовления посуды у карелов и коми?", "options": ["Берёста", "Глина", "Жесть", "Стекло"], "correct": 0, "explanation": "Берёста — традиционный материал для утвари и поделок."}
        ]
    }
}

# Хранилище данных пользователей
user_data = {}

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Формирование клавиатур
def get_main_menu():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Народы Севера", callback_data="test_north", color="#4CAF50")],
        [InlineKeyboardButton(text="Тюркские народы", callback_data="test_turkic", color="#4CAF50")],
        [InlineKeyboardButton(text="Народы Кавказа", callback_data="test_caucasus", color="#4CAF50")],
        [InlineKeyboardButton(text="Финно-угорские народы", callback_data="test_finno", color="#4CAF50")],
        [InlineKeyboardButton(text="Случайный тест", callback_data="test_random", color="#4CAF50")],
        [InlineKeyboardButton(text="Мои результаты", callback_data="stats", color="#2196F3")],
        [InlineKeyboardButton(text="Источники", callback_data="sources", color="#2196F3")]
    ])

def get_answer_keyboard(options):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=opt, callback_data=f"answer_{i}")]
        for i, opt in enumerate(options)
    ])

def get_back_menu_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="В главное меню", callback_data="menu")]
    ])

# Обработчики команд
@dp.message(Command("start"))
async def cmd_start(message: Message):
    user_id = message.from_user.id
    if user_id not in user_data:
        user_data[user_id] = {"history": []}
    await message.answer(
        "Привет! Это бот для подготовки к Большому этнографическому диктанту.\n"
        "Выберите тему теста:",
        reply_markup=get_main_menu()
    )

@dp.message(Command("menu"))
async def cmd_menu(message: Message):
    await message.answer("Главное меню:", reply_markup=get_main_menu())

# Обработчики нажатий кнопок
@dp.callback_query(F.data == "menu")
async def back_to_menu(callback: CallbackQuery):
    await callback.message.edit_text("Главное меню:", reply_markup=get_main_menu())
    await callback.answer()

@dp.callback_query(F.data.startswith("test_"))
async def start_test(callback: CallbackQuery):
    user_id = callback.from_user.id
    test_key = callback.data.split("_")[1]

    if test_key == "random":
        test_key = random.choice(list(TESTS.keys()))

    questions = TESTS[test_key]["questions"].copy()
    random.shuffle(questions)

    user_data[user_id]["current_test"] = {
        "test_name": TESTS[test_key]["name"],
        "questions": questions,
        "current": 0,
        "score": 0,
        "total": len(questions)
    }

    await send_question(callback, user_id)

async def send_question(callback, user_id):
    data = user_data[user_id]["current_test"]
    if data["current"] >= data["total"]:
        await show_results(callback, user_id)
        return

    q = data["questions"][data["current"]]
    text = f"{data['test_name']}\nВопрос {data['current']+1} из {data['total']}\n\n{q['text']}"
    await callback.message.answer(text, reply_markup=get_answer_keyboard(q["options"]))
    await callback.answer()

@dp.callback_query(F.data.startswith("answer_"))
async def handle_answer(callback: CallbackQuery):
    user_id = callback.from_user.id
    if "current_test" not in user_data.get(user_id, {}):
        await callback.answer("Сначала выберите тест", show_alert=True)
        return

    data = user_data[user_id]["current_test"]
    chosen = int(callback.data.split("_")[1])
    q = data["questions"][data["current"]]

    if chosen == q["correct"]:
        data["score"] += 1
        feedback = "Верно!\n"
    else:
        feedback = f"Неверно. Правильный ответ: {q['options'][q['correct']]}\n"

    feedback += f"Пояснение: {q['explanation']}"
    await callback.message.answer(feedback, reply_markup=get_back_menu_keyboard())
    data["current"] += 1

    await asyncio.sleep(2)
    await send_question(callback, user_id)
    await callback.answer()

async def show_results(callback, user_id):
    data = user_data[user_id]["current_test"]
    percentage = (data["score"] / data["total"]) * 100

    if percentage == 100:
        grade = "Отлично"
    elif percentage >= 75:
        grade = "Хорошо"
    elif percentage >= 50:
        grade = "Удовлетворительно"
    else:
        grade = "Рекомендуется повторить материал"

    # Сохранение результата в историю
    user_data[user_id]["history"].append({
        "test": data["test_name"],
        "score": data["score"],
        "total": data["total"],
        "percentage": percentage
    })
    if len(user_data[user_id]["history"]) > 5:
        user_data[user_id]["history"].pop(0)

    result_text = (
        f"Тест завершён!\n\n"
        f"Результат: {data['score']} из {data['total']}\n"
        f"Процент правильных ответов: {percentage:.0f}%\n"
        f"Оценка: {grade}\n\n"
        f"Попробуйте другую тему или пройдите случайный тест."
    )
    await callback.message.answer(result_text, reply_markup=get_main_menu())
    del user_data[user_id]["current_test"]
    await callback.answer()

@dp.callback_query(F.data == "stats")
async def show_stats(callback: CallbackQuery):
    user_id = callback.from_user.id
    history = user_data.get(user_id, {}).get("history", [])
    
    if not history:
        text = "Вы ещё не проходили тесты. Выберите тему в меню."
    else:
        text = "📊 Ваши последние результаты:\n\n"
        for i, res in enumerate(history, 1):
            text += f"{i}. {res['test']}: {res['score']}/{res['total']} ({res['percentage']:.0f}%)\n"
        text += "\nУдачи в следующих тестах!"
        
    await callback.message.answer(text, reply_markup=get_back_menu_keyboard())
    await callback.answer()

@dp.callback_query(F.data == "sources")
async def show_sources(callback: CallbackQuery):
    await callback.message.answer(
        "Источники вопросов:\n"
        "1. Официальный сайт: myetno.ru\n"
        "2. Архив заданий прошлых лет\n"
        "3. Открытые материалы ФАДН России",
        reply_markup=get_back_menu_keyboard()
    )
    await callback.answer()

# Запуск бота
async def main():
    print("Бот запущен. Откройте Telegram и нажмите /start")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
