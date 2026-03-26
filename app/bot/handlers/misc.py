from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.bot.keyboards.misc_menu import get_misc_menu
from app.bot.keyboards.main_menu import get_main_menu
from app.bot.states.misc_states import MiscStates
from app.db.session import SessionLocal
from app.services.history_service import HistoryService
from app.services.misc_service import MiscService

router = Router()

@router.message(F.text == "Прочее")
async def misc_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Раздел прочих алгоритмов. Выбери операцию:",
        reply_markup=get_misc_menu(),
    )

@router.message(F.text == "Пошаговый пример (Прочее)")
async def misc_example(message: Message, state: FSMContext):
    await state.clear()
    text = (
        "Пошаговый пример (прочее)\n"
        "Пузырьковая сортировка для 5 3 8 1:\n"
        "  Проход 1: [5 3 8 1] -> сравниваем пары → [3 5 1 8]\n"
        "  Проход 2: [3 5 1 8] -> [3 1 5 8]\n"
        "  Проход 3: [3 1 5 8] -> [1 3 5 8] (ранний выход, обменов нет)\n"
        "Треугольник Паскаля 5 строк:\n"
        "  1\n  1 1\n  1 2 1\n  1 3 3 1\n  1 4 6 4 1\n"
        "Можешь вводить свои числа или количество строк — шаги аналогичны."
    )
    await message.answer(text, reply_markup=get_misc_menu())

@router.message(F.text == "Треугольник Паскаля")
async def ask_pascal_rows(message: Message, state: FSMContext):
    await state.set_state(MiscStates.waiting_for_pascal_rows)
    await message.answer("Сколько строк сгенерировать? Введи целое число.")

@router.message(MiscStates.waiting_for_pascal_rows)
async def handle_pascal(message: Message, state: FSMContext):
    service = MiscService()
    try:
        rows = int(message.text.strip())
        result = service.build_pascal_triangle(rows)
    except ValueError as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="misc",
            operation="pascal",
            input_data=message.text,
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())

@router.message(F.text == "Пузырьковая сортировка")
async def ask_bubble_sort(message: Message, state: FSMContext):
    await state.set_state(MiscStates.waiting_for_bubble_sort_input)
    await message.answer(
        "Введи числа через пробел или запятую, я отсортирую их:\nПример: 5 3 8 1"
    )

@router.message(MiscStates.waiting_for_bubble_sort_input)
async def handle_bubble_sort(message: Message, state: FSMContext):
    service = MiscService()
    try:
        result = service.sort_numbers(message.text)
    except ValueError as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="misc",
            operation="bubble_sort",
            input_data=message.text,
            result_data=result,
        )

    await state.clear()
    await message.answer(f"Отсортированный список: {result}", reply_markup=get_main_menu())
