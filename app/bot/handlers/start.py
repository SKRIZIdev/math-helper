from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from app.bot.keyboards.main_menu import get_main_menu

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        "Привет! Я учебный бот по булевой алгебре, графам и алгоритмам.\n"
        "Выбери нужный раздел.\n"
        "В разделе булевой алгебры есть кнопка «Справка по операциям».",
        reply_markup=get_main_menu(),
    )

@router.message(lambda message: message.text == "Назад в меню")
async def back_to_menu(message: Message):
    await message.answer(
        "Главное меню:",
        reply_markup=get_main_menu(),
    )
