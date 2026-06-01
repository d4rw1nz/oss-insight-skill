# list-pull-request-creators

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-pull-request-creators --path owner=pingcap --path repo=tidb --query sort=first_pr_merged_at-desc --query page_size=50
```

- Method/path: `GET /repos/{owner}/{repo}/pull_request_creators/`
- Purpose: identify top pull request contributors for a repository, including PR count and first PR/merge time; use to inspect contributor concentration.
- Query parameters:
  - `sort` string, optional, enum `login`, `prs`, `prs-desc`, `first_pr_opened_at`, `first_pr_opened_at-desc`, `first_pr_merged_at`, `first_pr_merged_at-desc`, default `prs-desc`.
  - `exclude_bots` boolean, optional, default `true`.
  - `page` integer, optional, default `1`.
  - `page_size` integer, optional, default `30`, max `100`.
- Response columns: `id`, `login`, `name`, `prs`, `first_pr_opened_at`, `first_pr_merged_at`.
