from sqlalchemy import desc, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import CalculationHistory

class HistoryRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def add_record(
        self,
        user_id: int,
        category: str,
        operation: str,
        input_data: str,
        result_data: str,
    ) -> CalculationHistory:
        record = CalculationHistory(
            user_id=user_id,
            category=category,operation=operation,
            input_data=input_data,
            result_data=result_data,
        )
        self.session.add(record)
        await self.session.commit()
        await self.session.refresh(record)
        return record

    async def get_user_history(
        self,
        user_id: int,
        limit: int = 10
    ) -> list[CalculationHistory]:
        result = await self.session.execute(
            select(CalculationHistory)
            .where(CalculationHistory.user_id == user_id)
            .order_by(desc(CalculationHistory.created_at))
            .limit(limit)
        )
        return list(result.scalars().all())