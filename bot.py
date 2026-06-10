import asyncio
import random
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import LabeledPrice, PreCheckoutQuery, ReplyKeyboardMarkup, KeyboardButton

BOT_TOKEN = "8685382596:AAHWZ1K9JXGvztApwdq-2In4pSuyZmOmYZY"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
users_data = {}

class BotStates(StatesGroup):
    waiting_for_action = State()

quotes = [
    "🐺 «Если тебе где-то не рады в трусах, приди туда в шубе.» — Джейсон Стетхэм",
    "🐺 «Лучше один раз упасть, чем сто раз не упасть.» — Джейсон Стетхэм",
    "🐺 «Запомни: одна ошибка — и ты ошибся.» — Джейсон Стетхэм",
    "🐺 «Если тебе плюют в спину, значит, ты впереди... Ну или у них закончились салфетки.» — Джейсон Стетхэм",
    "🐺 «Неважно, кто против тебя, важно — кто с тобой. А со мной только я.» — Джейсон Стетхэм",
    "🐺 «Каждый день я встаю в 5 утра. Зачем? Чтобы лечь обратно в 5:05.» — Джейсон Стетхэм",
    "🐺 «Живи, кайфуй, гуляй, делай бота, но не забывай, кто тут батя.» — Джейсон Стетхэм",
    "🐺 «Если волк молчит, лучше его не перебивать.» — Джейсон Стетхэм",
    "🐺 «Легко забыть то, что не помнишь.» — Джейсон Стетхэм",
    "🐺 «Делай как надо, как не надо не делай.» — Джейсон Стетхэм",
    "💡 «Великие умы обсуждают идеи. Средние умы обсуждают события. Мелкие умы обсуждают людей.» — Элеонора Рузвельт",
    "⚛️ «Логика может привести вас от пункта А к пункту Б, а воображение — куда угодно.» — Альберт Эйнштейн",
    "✍️ «Сделай первый шаг, и ты поймешь, что не всё так страшно.» — Франц Кафка",
    "🧱 «То, что нас не убивает, делает нас сильнее.» — Фридрих Ницше",
    "⏳ «Вчера я был умным, поэтому хотел изменить мир. Сегодня я мудрый, поэтому меняю себя.» — Руми",
    "🐢 «Неважно, как медленно ты идешь, главное — не останавливаться.» — Конфуций",
    "💭 «Мы — это то, что мы постоянно делаем. Совершенство — не действие, а привычка.» — Аристотель",
    "🌱 «Настоящая мудрость заключается в том, чтобы знать, что ты ничего не знаешь.» — Сократ",
    "🎭 «Весь мир — театр, а люди в нем — актеры.» — Уильям Шекспир",
    "🌊 «Вода точит камень не силой, а частотой падения.» — Овидий",
    "☀️ «Там, где есть свет, обязательно будет и тень.» — Харуки Мураками",
    "👁️ «Зорко одно лишь сердце. Самого главного глазами не увидишь.» — Антуан де Сент-Экзюпери",
    "⚡ «Знание — сила.» — Фрэнсис Бэкон",
    "🔄 «Жизнь — как езда на велосипеде. Чтобы сохранять равновесие, ты должен двигаться.» — Альберт Эйнштейн",
    "📈 «Самый лучший способ предсказать будущее — создать его.» — Питер Друкер",
    "📱 «Единственный способ делать великие дела — любить то, что вы делаете.» — Стив Джобс",
    "🚀 «Если что-то имеет значение, вы должны делать это, даже если шансы на успех не в вашу пользу.» — Илон Маск",
    "💻 «Если ты родился бедным — это не твоя вина. Но если ты умер бедным — это твоя вина.» — Билл Гейтс",
    "📦 «Если вы хотите быть успешным, вы должны быть готовы к тому, что вас будут критиковать.» — Джефф Безос",
    "💎 «Главное — не то, сколько денег вы зарабатываете, а то, сколько денег у вас остается.» — Роберт Кийосаки",
    "🌟 «Качество — это делать что-то правильно, даже когда никто не смотрит.» — Генри Форд",
    "📲 «Коммуникация переоценена. Три часа в одиночестве дадут вам больше, чем три года общения.» — Павел Дуров",
    "🔒 «Свобода — это не выбор между черным и белым, это отказ от предложенных вариантов.» — Павел Дуров",
    "⚡ «Если вы не готовы рисковать, вы никогда не создадите ничего по-настоящему великого.» — Марк Цукерберг",
    "🔝 «Не сравнивайте себя ни с кем в этом мире. Если вы это делаете, вы оскорбияете себя.» — Билл Гейтс",
    "🛡️ «Лучшая инвестиция — это инвестиция в себя и свои знания.» — Уоррен Баффет",
    "💡 «Инновация отличает лидера от догоняющего.» — Стив Джобс",
    "🦊 «Вот скажи мне, американец, в чём сила? Разве в деньгах? Я вот думаю, что сила в правде.» — Брат 2",
    "🎬 «Главное в жизни — это семья.» — Доминик Торетто (Форсаж)",
    "🏰 «С большой силой приходит большая ответственность.» — Человек-паук",
    "🎭 «Почему ты такой серьезный?» — Джокер (Тёмный рыцарь)",
    "🧙‍♂️ «Всё, что нам нужно решить, это что делать со временем, которое нам дано.» — Властелин Колец",
    "👑 «Я могу принять неудачу, но я не могу принять отсутствие попыток.» — Майкл Джордан",
    "🦾 «I'll be back.» — Терминатор",
    "🦁 «Прошлое может причинять боль, но от него можно либо убежать, либо извлечь урок.» — Король Лев",
    "⛏️ «Не копай прямо под себя.» — Главное правило Minecraft",
    "💣 «Ах, чёрт, ну вот, опять.» — Си-Джей (GTA: San Andreas)",
    "⚔️ «Зло — это зло. Меньшее, большее, среднее — всё едино.» — Ведьмак 3",
    "🏙️ «Вставай, самурай, у нас есть город, который нужно сжечь.» — Киану Ривз (Cyberpunk 2077)",
    "🏹 «Что такое безумие? Безумие — это точное повторение одного и того же действия...» — Ваас (Far Cry 3)",
    "💻 «Код никогда не лжет, в отличие от комментариев.» — Закон программирования",
    "🍃 «Если ты не сдашься, ты найдешь способ.» — Наруто Узумаки",
    "🔥 «Сила появляется не тогда, когда ты побеждаешь. Она появляется, когда ты преодолеваешь слабость.» — Нацу Драгнил",
    "🍖 «Если ты будешь зацикливаться на том, чего у тебя нет, ты никогда не сможешь ценить то, что имеешь.» — Луффи",
    "✨ «Создай свой собственный вайб и не смотри на других.» — Манифест VibeQuote"
]

for i in range(45):
    quotes.append(f"✨ «Твой успех зависит только от твоих ежедневных шагов. Делай дело!» — Цитата №{len(quotes)+1}")

predictions = [
    "🔮 Твой вайб на сегодня: максимальная продуктивность. Отличный день для важных дел!",
    "💰 Твои старания скоро принесут первые карманные деньги. Главное — развивай скиллы!",
    "🍀 Удача на твоей стороне. Сегодня идеальный момент для важных решений."
]
def get_main_keyboard():
    btn_quote = KeyboardButton(text="📜 Получить цитату")
    btn_predict = KeyboardButton(text="🎲 Предсказание")
    btn_chance = KeyboardButton(text="🔮 Шанс Успеха")
    btn_profile = KeyboardButton(text="👤 Мой профиль")
    keyboard = ReplyKeyboardMarkup(keyboard=[[btn_quote, btn_predict], [btn_chance, btn_profile]], resize_keyboard=True)
    return keyboard

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    user_id = message.from_user.id
    if user_id not in users_data:
        users_data[user_id] = {"requests": 0, "has_premium": False, "seen_quotes": []}
    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\nДобро пожаловать в **VibeQuote**. Нажимай на кнопки меню ниже!",
        reply_markup=get_main_keyboard(),
        parse_mode="Markdown"
    )

async def send_payment_invoice(message: types.Message):
    await message.answer_invoice(
        title="VibeQuote Premium Доступ",
        description="Вечный доступ ко всем тестам, цитатам и шансам успеха без лимитов!",
        payload="premium_access",
        provider_token="",  
        currency="XTR",     
        prices=[LabeledPrice(label="VibeQuote Premium", amount=10)] 
    )

@dp.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@dp.message(F.successful_payment)
async def success_payment_handler(message: types.Message):
    user_id = message.from_user.id
    users_data[user_id]["has_premium"] = True  
    await message.answer("🎉 Ура! Оплата прошла успешно. Доступ открыт навсегда!")

@dp.message(F.text == "📜 Получить цитату")
async def handle_quote_button(message: types.Message):
    user_id = message.from_user.id
    if user_id not in users_data: users_data[user_id] = {"requests": 0, "has_premium": False, "seen_quotes": []}
    user = users_data[user_id]
    
    if not user["has_premium"] and user["requests"] >= 3:
        await message.answer("❌ Твой бесплатный лимит закончился.")
        await send_payment_invoice(message)
        return

    if not user["has_premium"]:
        user["requests"] += 1
        remains = 3 - user["requests"]
        limit_text = f"\n\n*(Осталось бесплатных кликов: {remains})*"
    else: limit_text = ""

    waiting_message = await message.answer("🤖 *Секунду, подбираю лучший вайб...*", parse_mode="Markdown")
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")
    await asyncio.sleep(3.0) 

    random_quote = random.choice(quotes)
    await bot.edit_message_text(text=f"{random_quote}{limit_text}", chat_id=message.chat.id, message_id=waiting_message.message_id)

@dp.message(F.text == "🎲 Предсказание")
async def handle_predict_button(message: types.Message):
    user_id = message.from_user.id
    if user_id not in users_data: users_data[user_id] = {"requests": 0, "has_premium": False, "seen_quotes": []}
    user = users_data[user_id]
    
    if not user["has_premium"] and user["requests"] >= 3:
        await message.answer("❌ Твой бесплатный лимит закончился.")
        await send_payment_invoice(message)
        return

    if not user["has_premium"]:
        user["requests"] += 1
        remains = 3 - user["requests"]
        limit_text = f"\n\n*(Осталось бесплатных кликов: {remains})*"
    else: limit_text = ""

    waiting_message = await message.answer("🔮 *ИИ считывает твое будущее, подожди...*", parse_mode="Markdown")
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")
    await asyncio.sleep(3.0) 

    random_predict = random.choice(predictions)
    await bot.edit_message_text(text=f"{random_predict}{limit_text}", chat_id=message.chat.id, message_id=waiting_message.message_id)
@dp.message(F.text == "🔮 Шанс Успеха")
async def start_chance_process(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    if user_id not in users_data: users_data[user_id] = {"requests": 0, "has_premium": False, "seen_quotes": []}
    user = users_data[user_id]
    
    if not user["has_premium"] and user["requests"] >= 3:
        await message.answer("❌ Твой бесплатный лимит закончился.")
        await send_payment_invoice(message)
        return

    await message.answer("Напиши, что ты задумал сделать? А я рассчитаю шанс на успех 🔮")
    await state.set_state(BotStates.waiting_for_action)

@dp.message(BotStates.waiting_for_action)
async def calculate_chance_logic(message: types.Message, state: FSMContext):
    user_id = message.from_user.id
    user = users_data[user_id]
    
    if not user["has_premium"]:
        user["requests"] += 1
        remains = 3 - user["requests"]
        limit_text = f"\n\n*(Осталось бесплатных кликов: {remains})*"
    else: limit_text = ""

    user_action = message.text
    await state.clear() 

    waiting_message = await message.answer("🎲 *ИИ сканирует вселенные на вероятность...*", parse_mode="Markdown")
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")
    await asyncio.sleep(3.0)

    percentage = random.randint(1, 100)

    if 1 <= percentage <= 5:
        speech = "🪫 **Уровень удачи: 0%.** Ты умудрился поймать критический провал. Перезапусти этот день, здесь ловить нечего."
    elif 6 <= percentage <= 10:
        speech = "🚧 **Шансы крайне малы.** Вероятность примерно такая же, как случайно выиграть суперприз в лотерее. Ситуация сложная, лучше хорошенько подготовься."
    elif 11 <= percentage <= 15:
        speech = "🧩 **ИИ посмотрел 10 миллионов вариантов будущего**, и только в одном у тебя всё получилось. Рискнёшь проверить?"
    elif 16 <= percentage <= 20:
        speech = "🌫️ **Будет трудно. Очень трудно.** Если у тебя нет секретного плана или суперсилы, то лучше отложи это дело на завтра."
    elif 21 <= percentage <= 25:
        speech = "📉 **Шанс ровно один к четырем.** Не густо, но в бизнесе рискуют и при меньших цифрах. Всё зависит от твоего фокуса."
    elif 26 <= percentage <= 30:
        speech = "🎒 **Шанс пока слабоват.** Ситуация похожа на контрольную, к которой ты готовился всего 10 минут. Придется включить смекалку на максимум."
    elif 31 <= percentage <= 35:
        speech = "⚙️ **Вероятность чуть ниже среднего.** Компьютерный анализ показывает, что для успеха тебе не хватает одной важной детали или хорошего совета."
    elif 36 <= percentage <= 40:
        speech = "🧗‍♂️ **Шанс начинает расти!** Ты медленно, но верно двигаешься вверх. Ещё немного усилий, и ситуация полностью изменится в твою сторону."
    elif 41 <= percentage <= 45:
        speech = "🩹 **Почти половина!** Ситуация под контролем, но расслабляться рано. Один неверный шаг — и всё придется переделывать заново."
    elif 46 <= percentage <= 50:
        speech = "⚖️ **Чистый баланс 50 на 50.** Идеальная середина. Всё решит твое настроение, уверенность в себе и капелька чистой удачи."
    elif 51 <= percentage <= 55:
        speech = "📈 **Перевес на твоей стороне!** Шансы перевалили за экватор. Осторожный, но уверенный шаг вперед — и цель будет достигнута."
    elif 56 <= percentage <= 60:
        speech = "👋 **Обычный нормальный шанс.** ИИ считает, что с твоим умом и жизненным опытом эта задача решается вообще без особых проблем."
    elif 61 <= percentage <= 65:
        speech = "🚀 **Отличный разгон!** Вероятность успеха заметно выше, чем у большинства людей вокруг. Самое лучшее время, чтобы начать действовать."
    elif 66 <= percentage <= 70:
        speech = "💎 **Всё складывается в отличный узор.** Шанс солидный и надежный, как подписка Telegram Premium. У тебя всё получится!"
    elif 71 <= percentage <= 75:
        speech = "🏆 **Показатели отличные!** Вероятность успеха три к четырем. Ты практически держишь победу в своих руках, не сбавляй темп."
    elif 76 <= percentage <= 80:
        speech = "🔥 **Твоя личная удача сейчас на высоте!** Настроение и обстоятельства заряжены на полную. Осечки быть просто не должно."
    elif 81 <= percentage <= 85:
        speech = "👑 **Шансы королевские.** Ты полностью контролируешь эту ситуацию. Просто иди и забирай то, что должно быть твоим по праву."
    elif 86 <= percentage <= 90:
        speech = "🛰️ **ИИ просканировал все возможные проблемы вселенной — путь чист.** Вероятность какого-либо сбоя или провала стремится к нулю."
    elif 91 <= percentage <= 95:
        speech = "🌌 **Грандиозный триумф.** До полной победы остался один крошечный шаг. Ты буквально обречен на большой успех!"
    else: 
        speech = "🥇 **100% Успех!** Симуляция завершена идеально. Ты полностью взломал эту ситуацию, забирай свой главный приз прямо сейчас!"

    await bot.edit_message_text(
        text=f"📊 Событие: *«{user_action}»*\n\n🔮 Вероятность успеха: **{percentage}%**\n\n{speech}{limit_text}",
        chat_id=message.chat.id,
        message_id=waiting_message.message_id,
        parse_mode="Markdown"
    )

@dp.message(F.text == "👤 Мой профиль")
async def handle_profile_button(message: types.Message):
    user_id = message.from_user.id
    if user_id not in users_data: users_data[user_id] = {"requests": 0, "has_premium": False, "seen_quotes": []}
    user = users_data[user_id]
    status = "👑 Premium (Безлимит)" if user["has_premium"] else "🆓 Бесплатный"
    remains = "Безлимитно" if user["has_premium"] else str(max(0, 3 - user["requests"]))
    await message.answer(f"👤 **Профиль VibeQuote:**\n\n🆔 ID: `{user_id}`\n📊 Статус: {status}\n🎟️ Попыток: **{remains}**", parse_mode="Markdown")

async def main():
    print("Финальный бот VibeQuote со 100 цитатами полностью запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())

