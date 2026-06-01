# pull-request-creators-history

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op pull-request-creators-history --path owner=pingcap --path repo=tidb --query per=month
```

- Method/path: `GET /repos/{owner}/{repo}/pull_request_creators/history/`
- Purpose: show how a repository's PR contributor base changes over time; use for contribution/community health trend.
- Query parameters:
  - `per` string, optional, enum `day`, `week`, `month`, default `month`.
  - `from` string, optional, default `2000-01-01`.
  - `to` string, optional, default `2099-01-01`.
- Response columns: `date`, `pull_request_creators`.
