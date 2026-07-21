import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv
from handlers.start import router as start_router


# Загружаем переменные из .env
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

# Создаем бота
bot = Bot(token=TOKEN)

# Создаем диспетчер
dp = Dispatcher()

dp.include_router(start_router)


# Запуск бота
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())