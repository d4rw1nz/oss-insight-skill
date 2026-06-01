# list-countries-of-stargazers

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-countries-of-stargazers --path owner=pingcap --path repo=tidb --query exclude_unknown=true
```

- Method/path: `GET /repos/{owner}/{repo}/stargazers/countries/`
- Purpose: show geographic distribution of a repository's stargazers; use for regional popularity/adoption signals.
- Query parameters:
  - `exclude_unknown` boolean, optional, default `true`.
  - `from` string, optional, default `2000-01-01`.
  - `to` string, optional, default `2099-01-01`.
- Response columns: `country_code`, `stargazers`, `percentage`.
- Data note: GitHub profile location coverage is limited; use `exclude_unknown=false` to include unknown rows.
