"""Small plain-text formatting helpers for OSSInsight scripts."""

from __future__ import annotations

from typing import Any


def heading(title: str, subtitle: str | None = None) -> str:
    out = f"=== {title} ==="
    if subtitle:
        out += f"\n{subtitle}"
    return out


def section(title: str) -> str:
    return f"\n--- {title} ---"


def fmt_value(value: Any) -> str:
    if value is None:
        return "N/A"
    return str(value)


def table(rows: list[dict[str, Any]], columns: list[str]) -> str:
    if not columns:
        return ""

    widths: dict[str, int] = {}
    for col in columns:
        max_content = max([len(fmt_value(row.get(col))) for row in rows] + [len(col)])
        widths[col] = max(max_content, 8)

    def cell(col: str, value: Any) -> str:
        text = fmt_value(value)
        return text.rjust(widths[col]) if looks_numeric(text) else text.ljust(widths[col])

    lines = [" | ".join(col.ljust(widths[col]) for col in columns)]
    lines.append("-+-".join("-" * widths[col] for col in columns))
    for row in rows:
        lines.append(" | ".join(cell(col, row.get(col)) for col in columns))
    return "\n".join(lines)


def looks_numeric(value: str) -> bool:
    try:
        float(value.replace(",", ""))
        return True
    except ValueError:
        return False
