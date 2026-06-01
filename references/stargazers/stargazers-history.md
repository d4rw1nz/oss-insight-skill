# stargazers-history

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op stargazers-history --path owner=pingcap --path repo=tidb --query per=month --query from=2023-01-01 --query to=2023-12-31
```

- Method/path: `GET /repos/{owner}/{repo}/stargazers/history/`
- Purpose: show cumulative star history for a repository by day/week/month; use for popularity trend and growth comparison.
- Query parameters:
  - `per` string, optional, enum `day`, `week`, `month`, default `month`.
  - `from` string, optional, default `2000-01-01`.
  - `to` string, optional, default `2099-01-01`.
- Response columns: `date`, `stargazers`.
