from sqlalchemy.ext.asyncio import AsyncSession

from app.db.repositories.history import HistoryRepository
from app.db.repositories.users import UserRepository

class HistoryService:
    def __init__(self, session: AsyncSession):
        self.users = UserRepository(session)
        self.history = HistoryRepository(session)

    async def ensure_user(
        self,
        telegram_id: int,
        username: str | None,
        first_name: str | None,
    ):
        return await self.users.create_if_not_exists(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
        )

    async def save_calculation(
        self,
        telegram_id: int,
        username: str | None,
        first_name: str | None,
        category: str,
        operation: str,
        input_data: str,
        result_data: str,
    ):
        user = await self.ensure_user(telegram_id, username, first_name)
        return await self.history.add_record(
            user_id=user.id,
            category=category,
            operation=operation,
            input_data=input_data,
            result_data=result_data,
        )

    async def get_history(
        self,
        telegram_id: int,
        username: str | None,
        first_name: str | None,
        limit: int = 10,
    ):
        user = await self.ensure_user(telegram_id, username, first_name)
        return await self.history.get_user_history(user.id, limit=limit)