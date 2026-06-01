# collection-repo-ranking-by-stars

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op collection-repo-ranking-by-stars --path collection_id=10010 --query period=past_month
```

- Method/path: `GET /collections/{collection_id}/ranking_by_stars/`
- Purpose: compare repositories in one technical field by recent star growth, rank movement, and total stars; use for popularity momentum.
- Path parameters:
  - `collection_id` number, required.
- Query parameters:
  - `period` string, optional, enum `past_28_days`, `past_month`, default `past_28_days`.
- Response columns: `repo_id`, `repo_name`, `current_period_growth`, `current_period_rank`, `past_period_growth`, `past_period_rank`, `growth_pop`, `rank_pop`, `total`.
