from app.core.boolean.evaluator import build_truth_table


def build_sdnf(expression: str) -> str:
    table = build_truth_table(expression)
    variables = table["variables"]
    terms = []

    for row in table["rows"]:
        if row["result"] == 1:
            parts = []
            for var in variables:
                if row["values"][var] == 1:
                    parts.append(var)
                else:
                    parts.append(f"!{var}")
            terms.append("(" + " & ".join(parts) + ")")

    if not terms:
        return "0"

    return " | ".join(terms)


def build_sknf(expression: str) -> str:
    table = build_truth_table(expression)
    variables = table["variables"]
    terms = []

    for row in table["rows"]:
        if row["result"] == 0:
            parts = []
            for var in variables:
                if row["values"][var] == 1:
                    parts.append(f"!{var}")
                else:
                    parts.append(var)
            terms.append("(" + " | ".join(parts) + ")")

    if not terms:
        return "1"

    return " & ".join(terms)