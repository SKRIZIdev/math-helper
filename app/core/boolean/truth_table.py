from app.core.boolean.evaluator import build_truth_table


def truth_table_to_text(expression: str) -> str:
    table = build_truth_table(expression)
    variables = table["variables"]

    header = " | ".join(variables + [table["expression"]])
    separator = "-+-".join(["-" * len(v) for v in variables + [table["expression"]]])

    lines = [header, separator]

    for row in table["rows"]:
        values = [str(row["values"][var]) for var in variables]
        lines.append(" | ".join(values + [str(row["result"])]))

    return "\n".join(lines)