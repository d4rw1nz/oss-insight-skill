# list-issue-creators

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-issue-creators --path owner=pingcap --path repo=tidb --query sort=issues-desc --query page=1 --query page_size=30
```

- Method/path: `GET /repos/{owner}/{repo}/issue_creators/`
- Purpose: identify top issue reporters for a repository, including issue count and first issue time; use to inspect user/support concentration.
- Query parameters:
  - `sort` string, optional, enum `issues`, `issues-desc`, `first_issue_opened_at`, `first_issue_opened_at-desc`, `login`, default `issues-desc`.
  - `exclude_bots` boolean, optional, default `true`.
  - `page` integer, optional, default `1`.
  - `page_size` integer, optional, default `30`, max `100`.
- Response columns: `id`, `login`, `name`, `issues`, `first_issue_opened_at`.
