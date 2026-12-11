import pandas as pd


def format_markdown_table(table: pd.DataFrame) -> str:
    header_row = "| " + " | ".join(map(str, table.columns)) + " |"
    divider_row = "|" + "|".join("---" for _ in table.columns) + "|"
    body_rows = ["| " + " | ".join(map(str, row)) + " |" for row in table.values]
    return "\n".join([header_row, divider_row, *body_rows])
