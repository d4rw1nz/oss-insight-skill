# list-trending-repos

Use through the bundled script:

```bash
python3 scripts/ossinsight_call.py --op list-trending-repos --query period=past_week --query language=TypeScript
```

- Method/path: `GET /trends/repos/`
- Purpose: find recently trending repositories by language and period; use for ecosystem discovery or spotting fast-rising projects.
- Query parameters:
  - `period` string, optional, enum `past_24_hours`, `past_week`, `past_month`, `past_3_months`, default `past_24_hours`.
  - `language` string, optional, default `All`. Encode query values; for example `C++` must be `C%2B%2B`.
- Supported `language` values: `All`, `JavaScript`, `Java`, `Python`, `PHP`, `C++`, `C#`, `TypeScript`, `Shell`, `C`, `Ruby`, `Rust`, `Go`, `Kotlin`, `HCL`, `PowerShell`, `CMake`, `Groovy`, `PLpgSQL`, `TSQL`, `Dart`, `Swift`, `HTML`, `CSS`, `Elixir`, `Haskell`, `Solidity`, `Assembly`, `R`, `Scala`, `Julia`, `Lua`, `Clojure`, `Erlang`, `Common Lisp`, `Emacs Lisp`, `OCaml`, `MATLAB`, `Objective-C`, `Perl`, `Fortran`.
- Response columns: `repo_id`, `repo_name`, `primary_language`, `description`, `stars`, `forks`, `pull_requests`, `pushes`, `total_score`, `contributor_logins`, `collection_names`.
