from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

def get_main_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Булева алгебра")],
            [KeyboardButton(text="Графы")],
            [KeyboardButton(text="Прочее")],
            [KeyboardButton(text="История")],
        ],
        resize_keyboard=True,
    )