from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

def get_misc_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Треугольник Паскаля")],
            [KeyboardButton(text="Пузырьковая сортировка")],
            [KeyboardButton(text="Пошаговый пример (Прочее)")],
            [KeyboardButton(text="Назад в меню")],
        ],
        resize_keyboard=True,
    )
