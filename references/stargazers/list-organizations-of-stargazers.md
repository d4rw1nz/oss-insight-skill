# list-organizations-of-stargazers

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-organizations-of-stargazers --path owner=pingcap --path repo=tidb --query exclude_unknown=false
```

- Method/path: `GET /repos/{owner}/{repo}/stargazers/organizations/`
- Purpose: show which organizations a repository's stargazers belong to; use for company interest and adoption signals.
- Query parameters:
  - `exclude_unknown` boolean, optional, default `true`.
  - `from` string, optional, default `2000-01-01`.
  - `to` string, optional, default `2099-01-01`.
- Response columns: `org_name`, `stargazers`, `percentage`.
- Data note: organization coverage is limited; use `exclude_unknown=false` to include unknown rows.
