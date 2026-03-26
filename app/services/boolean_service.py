from app.core.boolean.evaluator import BooleanExpressionError  # re-export for handlers
from app.core.boolean.sdnf_sknf import build_sdnf, build_sknf
from app.core.boolean.truth_table import truth_table_to_text
from app.core.boolean.analysis import (
    build_karnaugh_map,
    build_quine_table,
    build_zhegalkin_polynomial,
    simplify_expression,
)


class BooleanService:
    def get_truth_table(self, expression: str) -> str:
        return truth_table_to_text(expression)

    def get_sdnf_sknf(self, expression: str) -> str:
        sdnf = build_sdnf(expression)
        sknf = build_sknf(expression)
        return f"СДНФ:\n{sdnf}\n\nСКНФ:\n{sknf}"

    def simplify(self, expression: str) -> str:
        simplified = simplify_expression(expression)
        return f"Упрощенное выражение:\n{simplified}"

    def get_karnaugh_map(self, expression: str) -> str:
        return build_karnaugh_map(expression)

    def get_quine_table(self, expression: str) -> str:
        return build_quine_table(expression)

    def get_zhegalkin_polynomial(self, expression: str) -> str:
        poly = build_zhegalkin_polynomial(expression)
        return f"Полином Жегалкина:\n{poly}"
