# explorer-ask

Use through the bundled script:

```bash
python3 scripts/ossinsight_explorer.py "compare star history of grafana/grafana vs prometheus/prometheus"
```

- Method/path: `POST https://ossinsight.io/api/explorer/ask`
- Purpose: answer short natural-language OSSInsight questions by generating SQL and returning summary, assumptions, rows, and metadata; use for analysis that fixed APIs cannot express directly.
- Status: Explorer beta endpoint. It is more flexible than the documented Public API, but it is not part of the `https://api.ossinsight.io/v1` OpenAPI reference and may change.
- Request body:
  - `question` string, required. Natural-language OSSInsight dataset question.
- Request limit: keep `question` under 200 characters. Split large repository lists or multi-metric comparisons into smaller Explorer calls and merge the rows after querying.
- Response fields observed:
  - `question`
  - `revisedQuestion`
  - `assumptions`
  - `summary`
  - `sql`
  - `chart`
  - `fields`
  - `rows`
  - `rowCount`
  - `truncated`
  - `engines`
  - `plan`
  - `generatedAt`
  - `durationMs`

Prefer fixed Public API endpoints when the task maps directly to a documented endpoint; they are more stable and predictable.

Use this endpoint as a supplement for semantic or exploratory questions that fixed Public API endpoints cannot answer directly, such as repository activity, maintenance rhythm, custom time buckets, ad hoc event queries, and questions where SQL generation is useful.
