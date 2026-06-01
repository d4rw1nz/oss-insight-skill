# list-organizations-of-issue-creators

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-organizations-of-issue-creators --path owner=pingcap --path repo=tidb --query exclude_unknown=true
```

- Method/path: `GET /repos/{owner}/{repo}/issue_creators/organizations/`
- Purpose: show which organizations open issues in a repository; use for company/user demand or adoption signals.
- Query parameters:
  - `exclude_unknown` boolean, optional, default `true`.
  - `from` string, optional, default `2000-01-01`.
  - `to` string, optional, default `2099-01-01`.
- Response columns: `org_name`, `issue_creators`, `percentage`.
