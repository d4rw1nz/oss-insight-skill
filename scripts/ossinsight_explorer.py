#!/usr/bin/env python3
"""Ask OSSInsight Explorer a natural-language OSSInsight dataset question.

This uses the non-streaming JSON mode of OSSInsight's Explorer endpoint.
"""

from __future__ import annotations

import argparse
import json
import socket
import sys
import urllib.error
import urllib.request

from ossinsight_text import heading, section, table


EXPLORER_URL = "https://ossinsight.io/api/explorer/ask"


def ask_explorer(question: str, timeout: int) -> object:
    payload = json.dumps({"question": question, "stream": False}).encode("utf-8")
    request = urllib.request.Request(
        EXPLORER_URL,
        data=payload,
        headers={
            "Accept": "application/json",
            "Content-Type": "application/json",
            "Origin": "https://ossinsight.io",
            "Referer": "https://ossinsight.io/explore",
            "User-Agent": "oss-insight-skill/1.0",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"HTTP {exc.code}: {body}") from exc
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, socket.gaierror):
            raise SystemExit(
                "Request failed: DNS/network is unavailable for ossinsight.io. "
                "Run from a network-enabled environment or approve network access."
            ) from exc
        raise SystemExit(f"Request failed: {exc.reason}") from exc

    try:
        return json.loads(body)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Response was not JSON: {body[:500]}") from exc


def format_text(data: object) -> str:
    if not isinstance(data, dict):
        return str(data)

    title = data.get("revisedQuestion") or data.get("question") or "OSSInsight Explorer"
    lines = [heading("OSSInsight Explorer", str(title))]

    if data.get("summary"):
        lines.append(section("Summary"))
        lines.append(str(data["summary"]))

    assumptions = data.get("assumptions")
    if isinstance(assumptions, list) and assumptions:
        lines.append(section("Assumptions"))
        lines.extend(f"- {item}" for item in assumptions)

    if data.get("sql"):
        lines.append(section("Generated SQL"))
        lines.append("```sql")
        lines.append(str(data["sql"]))
        lines.append("```")

    rows = data.get("rows")
    fields = data.get("fields")
    if isinstance(rows, list) and rows:
        lines.append(section("Rows"))
        if isinstance(fields, list) and fields:
            columns = [field.get("name") for field in fields if isinstance(field, dict) and field.get("name")]
        else:
            columns = list(rows[0].keys()) if isinstance(rows[0], dict) else []
        dict_rows = [row for row in rows if isinstance(row, dict)]
        lines.append(table(dict_rows, columns))
    else:
        lines.append(section("Rows"))
        lines.append("No rows returned.")

    lines.append(section("Metadata"))
    lines.append(f"Row count: {data.get('rowCount', 'N/A')} | Truncated: {data.get('truncated', 'N/A')}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Ask OSSInsight Explorer using non-streaming JSON mode.",
    )
    parser.add_argument("question", nargs="+", help="Natural-language OSSInsight dataset question.")
    parser.add_argument("--timeout", type=int, default=120, help="Request timeout in seconds.")
    args = parser.parse_args()

    question = " ".join(args.question)
    data = ask_explorer(question, args.timeout)
    print(format_text(data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
