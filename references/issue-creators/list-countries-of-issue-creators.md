# list-countries-of-issue-creators

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-countries-of-issue-creators --path owner=pingcap --path repo=tidb --query from=2023-01-01 --query to=2023-12-31
```

- Method/path: `GET /repos/{owner}/{repo}/issue_creators/countries/`
- Purpose: show geographic distribution of users opening issues; use for regional demand/adoption signals.
- Query parameters:
  - `exclude_unknown` boolean, optional, default `true`.
  - `from` string, optional, default `2000-01-01`.
  - `to` string, optional, default `2099-01-01`.
- Response columns: `country_code`, `issue_creators`, `percentage`.
