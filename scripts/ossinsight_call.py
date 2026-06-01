#!/usr/bin/env python3
"""Call OSSInsight Public API endpoints by operation id.

The base URL is intentionally fixed to the public OSSInsight API.
"""

from __future__ import annotations

import argparse
import socket
import json
import sys
import urllib.error
import urllib.parse
import urllib.request

from ossinsight_text import heading, section, table


BASE_URL = "https://api.ossinsight.io/v1"


OPERATIONS = {
    "list-collections": {
        "path": "/collections/",
        "path_params": [],
        "query_params": {},
    },
    "list-hot-collections": {
        "path": "/collections/hot/",
        "path_params": [],
        "query_params": {},
    },
    "list-trending-repos": {
        "path": "/trends/repos/",
        "path_params": [],
        "query_params": {
            "period": {
                "default": "past_24_hours",
                "enum": ["past_24_hours", "past_week", "past_month", "past_3_months"],
            },
            "language": {"default": "All"},
        },
    },
    "collection-repo-ranking-by-issues": {
        "path": "/collections/{collection_id}/ranking_by_issues/",
        "path_params": ["collection_id"],
        "query_params": {
            "period": {"default": "past_28_days", "enum": ["past_28_days", "past_month"]},
        },
    },
    "collection-repo-ranking-by-prs": {
        "path": "/collections/{collection_id}/ranking_by_prs/",
        "path_params": ["collection_id"],
        "query_params": {
            "period": {"default": "past_28_days", "enum": ["past_28_days", "past_month"]},
        },
    },
    "collection-repo-ranking-by-stars": {
        "path": "/collections/{collection_id}/ranking_by_stars/",
        "path_params": ["collection_id"],
        "query_params": {
            "period": {"default": "past_28_days", "enum": ["past_28_days", "past_month"]},
        },
    },
    "list-repos-of-collection": {
        "path": "/collections/{collection_id}/repos/",
        "path_params": ["collection_id"],
        "query_params": {},
    },
    "list-issue-creators": {
        "path": "/repos/{owner}/{repo}/issue_creators/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "sort": {
                "default": "issues-desc",
                "enum": [
                    "issues",
                    "issues-desc",
                    "first_issue_opened_at",
                    "first_issue_opened_at-desc",
                    "login",
                ],
            },
            "exclude_bots": {"default": "true"},
            "page": {"default": "1"},
            "page_size": {"default": "30", "max": "100"},
        },
    },
    "list-pull-request-creators": {
        "path": "/repos/{owner}/{repo}/pull_request_creators/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "sort": {
                "default": "prs-desc",
                "enum": [
                    "login",
                    "prs",
                    "prs-desc",
                    "first_pr_opened_at",
                    "first_pr_opened_at-desc",
                    "first_pr_merged_at",
                    "first_pr_merged_at-desc",
                ],
            },
            "exclude_bots": {"default": "true"},
            "page": {"default": "1"},
            "page_size": {"default": "30", "max": "100"},
        },
    },
    "list-countries-of-issue-creators": {
        "path": "/repos/{owner}/{repo}/issue_creators/countries/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "exclude_unknown": {"default": "true"},
            "from": {"default": "2000-01-01"},
            "to": {"default": "2099-01-01"},
        },
    },
    "issue-creators-history": {
        "path": "/repos/{owner}/{repo}/issue_creators/history/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "per": {"default": "month", "enum": ["day", "week", "month"]},
            "from": {"default": "2000-01-01"},
            "to": {"default": "2099-01-01"},
        },
    },
    "list-organizations-of-issue-creators": {
        "path": "/repos/{owner}/{repo}/issue_creators/organizations/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "exclude_unknown": {"default": "true"},
            "from": {"default": "2000-01-01"},
            "to": {"default": "2099-01-01"},
        },
    },
    "list-countries-of-stargazers": {
        "path": "/repos/{owner}/{repo}/stargazers/countries/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "exclude_unknown": {"default": "true"},
            "from": {"default": "2000-01-01"},
            "to": {"default": "2099-01-01"},
        },
    },
    "stargazers-history": {
        "path": "/repos/{owner}/{repo}/stargazers/history/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "per": {"default": "month", "enum": ["day", "week", "month"]},
            "from": {"default": "2000-01-01"},
            "to": {"default": "2099-01-01"},
        },
    },
    "list-organizations-of-stargazers": {
        "path": "/repos/{owner}/{repo}/stargazers/organizations/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "exclude_unknown": {"default": "true"},
            "from": {"default": "2000-01-01"},
            "to": {"default": "2099-01-01"},
        },
    },
    "list-countries-of-pr-creators": {
        "path": "/repos/{owner}/{repo}/pull_request_creators/countries/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "exclude_unknown": {"default": "true"},
            "from": {"default": "2000-01-01"},
            "to": {"default": "2099-01-01"},
        },
    },
    "pull-request-creators-history": {
        "path": "/repos/{owner}/{repo}/pull_request_creators/history/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "per": {"default": "month", "enum": ["day", "week", "month"]},
            "from": {"default": "2000-01-01"},
            "to": {"default": "2099-01-01"},
        },
    },
    "list-organizations-of-pr-creators": {
        "path": "/repos/{owner}/{repo}/pull_request_creators/organizations/",
        "path_params": ["owner", "repo"],
        "query_params": {
            "exclude_unknown": {"default": "true"},
            "from": {"default": "2000-01-01"},
            "to": {"default": "2099-01-01"},
        },
    },
}


def parse_pairs(values: list[str]) -> dict[str, str]:
    parsed: dict[str, str] = {}
    for value in values:
        if "=" not in value:
            raise SystemExit(f"Expected key=value, got: {value}")
        key, raw = value.split("=", 1)
        if not key:
            raise SystemExit(f"Missing key in pair: {value}")
        parsed[key] = raw
    return parsed


def build_url(op_name: str, path_values: dict[str, str], query_values: dict[str, str]) -> str:
    if op_name not in OPERATIONS:
        raise SystemExit(f"Unknown operation: {op_name}")

    spec = OPERATIONS[op_name]
    allowed_path = set(spec["path_params"])
    unknown_path = sorted(set(path_values) - allowed_path)
    if unknown_path:
        raise SystemExit(f"Unknown path parameter(s) for {op_name}: {', '.join(unknown_path)}")

    path = spec["path"]
    for name in spec["path_params"]:
        if name not in path_values:
            raise SystemExit(f"Missing required path parameter: {name}")
        encoded = urllib.parse.quote(path_values[name], safe="")
        path = path.replace("{" + name + "}", encoded)

    allowed_query = set(spec["query_params"])
    unknown_query = sorted(set(query_values) - allowed_query)
    if unknown_query:
        raise SystemExit(f"Unknown query parameter(s) for {op_name}: {', '.join(unknown_query)}")
    for key, value in query_values.items():
        enum = spec["query_params"][key].get("enum")
        if enum and value not in enum:
            raise SystemExit(f"Invalid value for {key}: {value}. Expected one of: {', '.join(enum)}")

    query = urllib.parse.urlencode(query_values)
    return f"{BASE_URL}{path}" + (f"?{query}" if query else "")


def call_url(url: str, timeout: int) -> tuple[dict[str, str], object]:
    request = urllib.request.Request(url, headers={"Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            headers = {key.lower(): value for key, value in response.headers.items()}
            body = response.read().decode("utf-8")
    except urllib.error.HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise SystemExit(f"HTTP {exc.code}: {body}") from exc
    except urllib.error.URLError as exc:
        if isinstance(exc.reason, socket.gaierror):
            raise SystemExit(
                "Request failed: DNS/network is unavailable for api.ossinsight.io. "
                "Run from a network-enabled environment or approve network access."
            ) from exc
        raise SystemExit(f"Request failed: {exc.reason}") from exc

    try:
        return headers, json.loads(body)
    except json.JSONDecodeError as exc:
        raise SystemExit(f"Response was not JSON: {body[:500]}") from exc


def format_schema(op_name: str) -> str:
    spec = OPERATIONS[op_name]
    lines = [heading(f"OSSInsight Operation: {op_name}")]
    lines.append(f"Path: {spec['path']}")
    lines.append(f"Path params: {', '.join(spec['path_params']) if spec['path_params'] else 'none'}")
    lines.append(section("Query Parameters"))
    if not spec["query_params"]:
        lines.append("none")
    else:
        for name, meta in spec["query_params"].items():
            details = []
            if "default" in meta:
                details.append(f"default={meta['default']}")
            if "enum" in meta:
                details.append("enum=" + "|".join(meta["enum"]))
            if "max" in meta:
                details.append(f"max={meta['max']}")
            lines.append(f"- {name}: {', '.join(details) if details else 'optional'}")
    return "\n".join(lines)


def format_text(op_name: str, url: str, headers: dict[str, str], data: object) -> str:
    lines = [heading(f"OSSInsight: {op_name}")]
    if not isinstance(data, dict):
        lines.append(str(data))
        return "\n".join(lines)

    payload = data.get("data") if isinstance(data.get("data"), dict) else {}
    rows = payload.get("rows", []) if isinstance(payload, dict) else []
    columns_meta = payload.get("columns", []) if isinstance(payload, dict) else []
    result = payload.get("result", {}) if isinstance(payload, dict) else {}

    if isinstance(result, dict):
        row_count = result.get("row_count", len(rows) if isinstance(rows, list) else 0)
        message = result.get("message", "N/A")
        lines.append(f"{message} | Rows: {row_count}")

    if isinstance(rows, list) and rows:
        lines.append(section("Rows"))
        if isinstance(columns_meta, list) and columns_meta:
            columns = [col.get("col") for col in columns_meta if isinstance(col, dict) and col.get("col")]
        else:
            columns = list(rows[0].keys()) if isinstance(rows[0], dict) else []
        dict_rows = [row for row in rows if isinstance(row, dict)]
        lines.append(table(dict_rows, columns))
    else:
        lines.append(section("Rows"))
        lines.append("No rows returned.")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Call OSSInsight Public API by operation id.")
    parser.add_argument("--list", action="store_true", help="Print available operation ids.")
    parser.add_argument("--schema", metavar="OPERATION", help="Print endpoint metadata for an operation.")
    parser.add_argument("--op", help="Operation id to call.")
    parser.add_argument("--path", action="append", default=[], help="Path parameter as key=value.")
    parser.add_argument("--query", action="append", default=[], help="Query parameter as key=value.")
    parser.add_argument("--url-only", action="store_true", help="Print the resolved URL without calling it.")
    parser.add_argument("--timeout", type=int, default=30, help="Request timeout in seconds.")
    args = parser.parse_args()

    if args.list:
        for name in sorted(OPERATIONS):
            print(name)
        return 0

    if args.schema:
        if args.schema not in OPERATIONS:
            raise SystemExit(f"Unknown operation: {args.schema}")
        print(format_schema(args.schema))
        return 0

    if not args.op:
        parser.error("Provide --op, --list, or --schema.")

    url = build_url(args.op, parse_pairs(args.path), parse_pairs(args.query))
    if args.url_only:
        print(url)
        return 0

    headers, data = call_url(url, args.timeout)
    print(format_text(args.op, url, headers, data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
