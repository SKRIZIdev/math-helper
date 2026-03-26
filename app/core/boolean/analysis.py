from sympy import symbols
from sympy.logic.boolalg import Equivalent, Implies, SOPform, simplify_logic

from app.core.boolean.evaluator import (
    BooleanExpressionError,
    build_truth_table,
    extract_variables,
    normalize_expression,
    to_rpn,
    tokenize,
)


def _rpn_to_sympy(rpn: list[str], variables: list[str]):
    sym_vars = {name: symbols(name) for name in variables}
    stack: list = []

    for token in rpn:
        if token in sym_vars:
            stack.append(sym_vars[token])
            continue

        if token == "!":
            if not stack:
                raise BooleanExpressionError("Ошибка унарной операции")
            stack.append(~stack.pop())
            continue

        if len(stack) < 2:
            raise BooleanExpressionError("Ошибка бинарной операции")

        b = stack.pop()
        a = stack.pop()

        if token == "&":
            stack.append(a & b)
        elif token == "|":
            stack.append(a | b)
        elif token == "->":
            stack.append(Implies(a, b))
        elif token == "~":
            stack.append(Equivalent(a, b))
        else:
            raise BooleanExpressionError(f"Неизвестная операция: {token}")

    if len(stack) != 1:
        raise BooleanExpressionError("Ошибка преобразования выражения")

    return stack[0], sym_vars


def simplify_expression(expression: str) -> str:
    expr = normalize_expression(expression)
    tokens = tokenize(expr)
    rpn = to_rpn(tokens)
    variables = extract_variables(expr)

    sym_expr, _ = _rpn_to_sympy(rpn, variables)
    simplified = simplify_logic(sym_expr, force=True)

    return str(simplified)


def build_karnaugh_map(expression: str) -> str:
    table = build_truth_table(expression)
    variables = table["variables"]
    if len(variables) == 0:
        raise BooleanExpressionError("Переменные не найдены")
    if len(variables) > 4:
        raise BooleanExpressionError("Карта Карно поддерживает до 4 переменных")

    value_map: dict[tuple[int, ...], int] = {}
    for row in table["rows"]:
        key = tuple(row["values"][var] for var in variables)
        value_map[key] = row["result"]

    def gray_code(bits: int) -> list[str]:
        if bits == 0:
            return [""]
        codes = ["0", "1"]
        for _ in range(bits - 1):
            codes = ["0" + c for c in codes] + ["1" + c for c in reversed(codes)]
        return codes

    row_vars = variables[: max(1, len(variables) // 2)]
    col_vars = variables[len(row_vars) :]

    row_codes = gray_code(len(row_vars))
    col_codes = gray_code(len(col_vars))

    header = f"{''.join(row_vars)}\\{''.join(col_vars)} | " + " | ".join(col_codes)
    separator = "-+-".join(["-" * len(row_codes[0] or "-") for _ in range(len(col_codes) + 1)])

    lines = [header, separator]

    for row_code in row_codes:
        values = []
        for col_code in col_codes:
            bits = tuple(int(b) for b in (row_code + col_code))
            value = value_map.get(bits, 0)
            values.append(str(value))
        lines.append(f"{row_code or '0'} | " + " | ".join(values))

    return "\n".join(lines)


def build_quine_table(expression: str) -> str:
    table = build_truth_table(expression)
    variables = table["variables"]
    n = len(variables)
    minterms: list[int] = []

    for row in table["rows"]:
        if row["result"] == 1:
            bits = [row["values"][var] for var in variables]
            index = int("".join(str(b) for b in bits), 2)
            minterms.append(index)

    if not minterms:
        return "Таблица Квайна: функция тождественно 0"

    groups: dict[int, list[str]] = {}
    for m in minterms:
        ones = bin(m).count("1")
        groups.setdefault(ones, []).append(format(m, f"0{n}b"))

    lines = ["Группировка минтермов по числу единиц:"]
    for ones in sorted(groups):
        group_values = ", ".join(groups[ones])
        lines.append(f"{ones}: {group_values}")

    sym_vars = symbols(variables)
    minimized = SOPform(sym_vars, minterms)
    lines.append("Минимизированное выражение (QM):")
    lines.append(str(minimized))

    return "\n".join(lines)


def build_zhegalkin_polynomial(expression: str) -> str:
    table = build_truth_table(expression)
    variables = table["variables"]
    n = len(variables)

    f_values = [row["result"] for row in table["rows"]]
    coeffs = f_values.copy()

    for i in range(n):
        step = 1 << i
        for mask in range(len(coeffs)):
            if mask & step:
                coeffs[mask] ^= coeffs[mask ^ step]

    terms = []
    for idx, coef in enumerate(coeffs):
        if coef == 0:
            continue
        if idx == 0:
            terms.append("1")
            continue

        bits = [(idx >> (n - pos - 1)) & 1 for pos in range(n)]
        monom = [variables[pos] for pos, bit in enumerate(bits) if bit == 1]
        terms.append("*".join(monom))

    if not terms:
        return "0"

    return " ^ ".join(terms)
