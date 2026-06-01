# list-countries-of-pr-creators

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-countries-of-pr-creators --path owner=pingcap --path repo=tidb --query exclude_unknown=true
```

- Method/path: `GET /repos/{owner}/{repo}/pull_request_creators/countries/`
- Purpose: show geographic distribution of pull request contributors; use for contributor community distribution.
- Query parameters:
  - `exclude_unknown` boolean, optional, default `true`.
  - `from` string, optional, default `2000-01-01`.
  - `to` string, optional, default `2099-01-01`.
- Response columns: `country_code`, `pull_request_creators`, `percentage`.
