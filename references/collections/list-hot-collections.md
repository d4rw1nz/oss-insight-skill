# list-hot-collections

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-hot-collections
```

- Method/path: `GET /collections/hot/`
- Purpose: find currently hot technical fields and leading repositories, including current rank, previous rank, and rank change.
- Parameters: none.
- Response columns: `id`, `name`, `repos`, `repo_id`, `repo_name`, `repo_current_period_rank`, `repo_past_period_rank`, `repo_rank_changes`.
