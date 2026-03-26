from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

def get_graph_menu() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(keyboard=[
            [KeyboardButton(text="BFS")],
            [KeyboardButton(text="DFS")],
            [KeyboardButton(text="Матрица смежности")],
            [KeyboardButton(text="Матрица инцидентности")],
            [KeyboardButton(text="Дейкстра")],
            [KeyboardButton(text="Пошаговый пример (Графы)")],
            [KeyboardButton(text="Назад в меню")],
        ],
        resize_keyboard=True,
    )
