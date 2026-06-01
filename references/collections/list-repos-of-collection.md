# list-repos-of-collection

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-repos-of-collection --path collection_id=10010
```

- Method/path: `GET /collections/{collection_id}/repos/`
- Purpose: expand a known collection ID into its member repositories; use before comparing all projects in a technical field.
- Path parameters:
  - `collection_id` number, required.
- Response columns: `repo_id`, `repo_name`.
