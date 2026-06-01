# list-collections

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-collections
```

- Method/path: `GET /collections/`
- Purpose: list available OSSInsight technical field collections and their IDs; call this before collection ranking or collection repo lookup when the collection ID is unknown.
- Parameters: none.
- Response columns: `id`, `name`.
