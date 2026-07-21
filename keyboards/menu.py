from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
notes_button = KeyboardButton(text="📝 Заметки")
tasks_button = KeyboardButton(text="✅ Задачи")
links_button = KeyboardButton(text="🔗 Ссылки")

ai_button = KeyboardButton(text="🤖 AI Чат")

settings_button = KeyboardButton(text="⚙️ Настройки")

profile_button = KeyboardButton(text="👤 Профиль")
menu = ReplyKeyboardMarkup(
    keyboard=[
        [notes_button, tasks_button],
        [links_button, ai_button],
        [settings_button, profile_button],
    ],
    resize_keyboard=True
)