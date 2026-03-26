from aiogram import Router
from aiogram.types import Message

from app.bot.keyboards.main_menu import get_main_menu
from app.db.session import SessionLocal
from app.services.history_service import HistoryService

router = Router()

@router.message(lambda message: message.text == "История")
async def show_history(message: Message):
    async with SessionLocal() as session:
        service = HistoryService(session)
        records = await service.get_history(
            telegram_id=message.from_user.id,
            username=message.from_user.username,
            first_name=message.from_user.first_name,
            limit=10,
        )

    if not records:
        await message.answer("История пока пуста.", reply_markup=get_main_menu())
        return

    lines = ["Последние вычисления:\n"]
    for idx, record in enumerate(records, start=1):
        lines.append(f"{idx}. [{record.category} / {record.operation}]\n"
            f"Ввод: {record.input_data}\n"
            f"Результат: {record.result_data}\n"
        )

    await message.answer("\n".join(lines), reply_markup=get_main_menu())