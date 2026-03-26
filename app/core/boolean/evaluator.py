import itertools
import re


class BooleanExpressionError(Exception):
    pass


def normalize_expression(expression: str) -> str:
    expr = expression.strip()

    replacements = {
        "AND": "&",
        "and": "&",
        "OR": "|",
        "or": "|",
        "NOT": "!",
        "not": "!",
        "¬": "!",
        "∧": "&",
        "∨": "|",
        "→": "->",
        "=>": "->",
        "↔": "~",
    }

    for old, new in replacements.items():
        expr = expr.replace(old, new)

    expr = expr.replace(" ", "")
    return expr


def extract_variables(expression: str) -> list[str]:
    variables = sorted(set(re.findall(r"[A-Z]", expression)))
    return variables


def tokenize(expression: str) -> list[str]:
    tokens = []
    i = 0

    while i < len(expression):
        if expression[i].isspace():
            i += 1
            continue

        if expression[i] in "()!&|~":
            tokens.append(expression[i])
            i += 1
            continue
        if expression[i:i+2] == "->":
            tokens.append("->")
            i += 2
            continue

        if expression[i].isalpha() and expression[i].upper() == expression[i]:
            tokens.append(expression[i])
            i += 1
            continue

        raise BooleanExpressionError(f"Некорректный символ: {expression[i]}")

    return tokens


def to_rpn(tokens: list[str]) -> list[str]:
    precedence = {
        "!": 5,
        "&": 4,
        "|": 3,
        "->": 2,
        "~": 1,
    }

    right_assoc = {"!", "->", "~"}

    output = []
    stack = []

    for token in tokens:
        if re.fullmatch(r"[A-Z]", token):
            output.append(token)
        elif token in precedence:
            while stack:
                top = stack[-1]
                if top == "(":
                    break
                if (
                    precedence.get(top, 0) > precedence[token]
                    or (
                        precedence.get(top, 0) == precedence[token]
                        and token not in right_assoc
                    )
                ):
                    output.append(stack.pop())
                else:
                    break
            stack.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while stack and stack[-1] != "(":
                output.append(stack.pop())
            if not stack:
                raise BooleanExpressionError("Несогласованные скобки")
            stack.pop()
        else:
            raise BooleanExpressionError(f"Неизвестный токен: {token}")

    while stack:
        if stack[-1] in "()":
            raise BooleanExpressionError("Несогласованные скобки")
        output.append(stack.pop())

    return output


def eval_rpn(rpn: list[str], values: dict[str, int]) -> int:
    stack = []

    for token in rpn:
        if re.fullmatch(r"[A-Z]", token):
            stack.append(values[token])
        elif token == "!":
            if not stack:
                raise BooleanExpressionError("Ошибка унарной операции")
            a = stack.pop()
            stack.append(int(not a))
        else:
            if len(stack) < 2:
                raise BooleanExpressionError("Ошибка бинарной операции")
            b = stack.pop()
            a = stack.pop()

            if token == "&":
                stack.append(a & b)
            elif token == "|":
                stack.append(a | b)
            elif token == "->":
                stack.append(int((not a) or b))
            elif token == "~":
                stack.append(int(a == b))
            else:
                raise BooleanExpressionError(f"Неизвестная операция: {token}")

    if len(stack) != 1:
        raise BooleanExpressionError("Ошибка вычисления выражения")

    return stack[0]


def build_truth_table(expression: str) -> dict:
    expr = normalize_expression(expression)
    tokens = tokenize(expr)
    rpn = to_rpn(tokens)
    variables = extract_variables(expr)

    if not variables:
        raise BooleanExpressionError("Переменные не найдены")

    rows = []
    for values_tuple in itertools.product([0, 1], repeat=len(variables)):
        values = dict(zip(variables, values_tuple))
        result = eval_rpn(rpn, values)
        rows.append({
            "values": values,
            "result": result,
        })

    return {
        "expression": expr,
        "variables": variables,
        "rows": rows,
    }