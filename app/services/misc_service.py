from app.core.misc.bubble_sort import bubble_sort
from app.core.misc.pascal import pascal_triangle


class MiscService:
    def build_pascal_triangle(self, rows: int) -> str:
        triangle = pascal_triangle(rows)
        lines = [" ".join(str(n) for n in row) for row in triangle]
        return "\n".join(lines)

    def sort_numbers(self, text: str) -> str:
        numbers = self._parse_numbers(text)
        sorted_numbers = bubble_sort(numbers)
        return " ".join(str(n) for n in sorted_numbers)

    @staticmethod
    def _parse_numbers(text: str) -> list[int]:
        try:
            numbers = [int(x) for x in text.replace(",", " ").split()]
        except ValueError as exc:
            raise ValueError("Используй только целые числа") from exc

        if not numbers:
            raise ValueError("Список чисел пуст")

        return numbers
