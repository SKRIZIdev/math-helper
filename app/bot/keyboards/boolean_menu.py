from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

def get_boolean_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Таблица истинности")],
            [KeyboardButton(text="СДНФ и СКНФ")],
            [KeyboardButton(text="Пошаговый пример (Булева)")],
            [KeyboardButton(text="Справка по операциям")],
            [KeyboardButton(text="Упростить выражение")],
            [KeyboardButton(text="Карта Карно")],
            [KeyboardButton(text="Таблица Квайна")],
            [KeyboardButton(text="Полином Жегалкина")],
            [KeyboardButton(text="Назад в меню")],
        ],
        resize_keyboard=True,
    )
