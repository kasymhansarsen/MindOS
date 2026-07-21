from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from keyboards.menu import menu

router = Router()


@router.message(Command("start"))
async def start_command(message: Message):
    await message.answer(
        "👋 Привет!\n\n"
        "Я MindOS — твой персональный AI-помощник.",
        reply_markup=menu
    )