# collection-repo-ranking-by-issues

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op collection-repo-ranking-by-issues --path collection_id=10010 --query period=past_month
```

- Method/path: `GET /collections/{collection_id}/ranking_by_issues/`
- Purpose: compare repositories in one technical field by recent issue activity, rank movement, and total issue volume; use for demand/support pressure signals.
- Path parameters:
  - `collection_id` number, required.
- Query parameters:
  - `period` string, optional, enum `past_28_days`, `past_month`, default `past_28_days`.
- Response columns: `repo_id`, `repo_name`, `current_period_growth`, `current_period_rank`, `past_period_growth`, `past_period_rank`, `growth_pop`, `rank_pop`, `total`.
