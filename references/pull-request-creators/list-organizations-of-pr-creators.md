# list-organizations-of-pr-creators

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-organizations-of-pr-creators --path owner=pingcap --path repo=tidb --query from=2023-01-01
```

- Method/path: `GET /repos/{owner}/{repo}/pull_request_creators/organizations/`
- Purpose: show which organizations contribute pull requests; use for company-backed development and ecosystem participation signals.
- Query parameters:
  - `exclude_unknown` boolean, optional, default `true`.
  - `from` string, optional, default `2000-01-01`.
  - `to` string, optional, default `2099-01-01`.
- Response columns: `org_name`, `pull_request_creators`, `percentage`.
