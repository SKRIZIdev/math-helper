from aiogram import F, Router
from aiogram.fsm.context import FSMContext
from aiogram.types import Message

from app.bot.keyboards.boolean_menu import get_boolean_menu
from app.bot.keyboards.main_menu import get_main_menu
from app.bot.states.boolean_states import BooleanStates
from app.db.session import SessionLocal
from app.services.boolean_service import BooleanService, BooleanExpressionError
from app.services.history_service import HistoryService

router = Router()

@router.message(F.text == "Булева алгебра")
async def boolean_menu(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(
        "Раздел булевой алгебры. Выбери операцию:",
        reply_markup=get_boolean_menu(),
    )

@router.message(F.text == "Таблица истинности")
async def ask_truth_table_expression(message: Message, state: FSMContext):
    await state.set_state(BooleanStates.waiting_for_truth_table_expression)
    await message.answer(
        "Введи логическое выражение.\nПример: (A & B) | !C"
    )

@router.message(F.text == "СДНФ и СКНФ")
async def ask_sdnf_sknf_expression(message: Message, state: FSMContext):
    await state.set_state(BooleanStates.waiting_for_sdnf_sknf_expression)
    await message.answer(
        "Введи логическое выражение.\nПример: (A & B) -> C"
    )

@router.message(F.text == "Пошаговый пример (Булева)")
async def boolean_example(message: Message, state: FSMContext):
    await state.clear()
    example_text = (
        "Пошаговый пример (булева алгебра)\n"
        "Выражение: (A & !B) | C\n"
        "1) Нормализация: пробелы убраны, операторы заменены на !, &, |, ->, ~ при необходимости.\n"
        "2) Таблица истинности (фрагмент):\n"
        "   A B C | (A & !B) | C | Итог\n"
        "   0 0 0 |    0     | 0 | 0\n"
        "   0 0 1 |    0     | 1 | 1\n"
        "   1 0 0 |    1     | 0 | 1\n"
        "   1 0 1 |    1     | 1 | 1\n"
        "   1 1 0 |    0     | 0 | 0\n"
        "3) СДНФ: берем строки с итогом 1 ⇒ (A & !B & !C) | (A & !B & C) | (!A & !B & C)\n"
        "4) Упрощение даёт: (A & !B) | C\n"
        "Переменные — заглавные латинские буквы, пробелы игнорируются."
    )
    await message.answer(example_text, reply_markup=get_boolean_menu())

@router.message(F.text == "Справка по операциям")
async def show_boolean_help(message: Message, state: FSMContext):
    help_text = (
        "Допустимые логические операции:\n"
        "• !  / NOT / ¬ — отрицание\n"
        "• &  / AND / ∧ — конъюнкция (И)\n"
        "• |  / OR  / ∨ — дизъюнкция (ИЛИ)\n"
        "• -> / => / → — импликация (если A, то B)\n"
        "• ~  / ↔ — эквивалентность (A равносильно B)\n"
        "Скобки () задают приоритет, пробелы игнорируются.\n"
        "Пример: (A & B) | !C -> D\n"
        "Переменные — заглавные латинские буквы (A, B, C ...)."
    )
    await state.clear()
    await message.answer(help_text, reply_markup=get_boolean_menu())

@router.message(F.text == "Упростить выражение")
async def ask_simplify_expression(message: Message, state: FSMContext):
    await state.set_state(BooleanStates.waiting_for_simplify_expression)
    await message.answer(
        "Введи логическое выражение для упрощения.\nПример: (A & B) | (A & !B)"
    )

@router.message(F.text == "Карта Карно")
async def ask_karnaugh_expression(message: Message, state: FSMContext):
    await state.set_state(BooleanStates.waiting_for_karnaugh_expression)
    await message.answer(
        "Введи выражение (до 4 переменных), построю карту Карно.\nПример: (A & B) | !C"
    )

@router.message(F.text == "Таблица Квайна")
async def ask_quine_expression(message: Message, state: FSMContext):
    await state.set_state(BooleanStates.waiting_for_quine_expression)
    await message.answer(
        "Введи выражение, построю таблицу Квайна и минимизацию.\nПример: (A & B) | (A & C)"
    )

@router.message(F.text == "Полином Жегалкина")
async def ask_zhegalkin_expression(message: Message, state: FSMContext):
    await state.set_state(BooleanStates.waiting_for_zhegalkin_expression)
    await message.answer(
        "Введи выражение, построю полином Жегалкина.\nПример: A | (B & !C)"
    )

@router.message(BooleanStates.waiting_for_truth_table_expression)
async def handle_truth_table(message: Message, state: FSMContext):
    service = BooleanService()

    try:
        result = service.get_truth_table(message.text)
    except BooleanExpressionError as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="boolean",
            operation="truth_table",
            input_data=message.text,
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())

@router.message(BooleanStates.waiting_for_sdnf_sknf_expression)
async def handle_sdnf_sknf(message: Message, state: FSMContext):
    service = BooleanService()

    try:
        result = service.get_sdnf_sknf(message.text)
    except BooleanExpressionError as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="boolean",
            operation="sdnf_sknf",
            input_data=message.text,
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())

@router.message(BooleanStates.waiting_for_simplify_expression)
async def handle_simplify(message: Message, state: FSMContext):
    service = BooleanService()

    try:
        result = service.simplify(message.text)
    except (BooleanExpressionError, ValueError) as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="boolean",
            operation="simplify",
            input_data=message.text,
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())

@router.message(BooleanStates.waiting_for_karnaugh_expression)
async def handle_karnaugh(message: Message, state: FSMContext):
    service = BooleanService()

    try:
        result = service.get_karnaugh_map(message.text)
    except (BooleanExpressionError, ValueError) as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="boolean",
            operation="karnaugh",
            input_data=message.text,
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())

@router.message(BooleanStates.waiting_for_quine_expression)
async def handle_quine(message: Message, state: FSMContext):
    service = BooleanService()

    try:
        result = service.get_quine_table(message.text)
    except (BooleanExpressionError, ValueError) as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="boolean",
            operation="quine",
            input_data=message.text,
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())

@router.message(BooleanStates.waiting_for_zhegalkin_expression)
async def handle_zhegalkin(message: Message, state: FSMContext):
    service = BooleanService()

    try:
        result = service.get_zhegalkin_polynomial(message.text)
    except (BooleanExpressionError, ValueError) as e:
        await message.answer(f"Ошибка: {e}")
        return

    async with SessionLocal() as session:
        history_service = HistoryService(session)
        await history_service.save_calculation(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            category="boolean",
            operation="zhegalkin",
            input_data=message.text,
            result_data=result,
        )

    await state.clear()
    await message.answer(result, reply_markup=get_main_menu())
