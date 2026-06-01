# issue-creators-history

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op issue-creators-history --path owner=pingcap --path repo=tidb --query per=week
```

- Method/path: `GET /repos/{owner}/{repo}/issue_creators/history/`
- Purpose: show how a repository's issue-reporting community changes over time; use for user engagement/support demand trend.
- Query parameters:
  - `per` string, optional, enum `day`, `week`, `month`, default `month`.
  - `from` string, optional, default `2000-01-01`.
  - `to` string, optional, default `2099-01-01`.
- Response columns: `date`, `issue_creators`.
