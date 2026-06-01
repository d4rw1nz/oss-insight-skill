---
name: oss-insight-skill
description: Use OSSInsight when users need insights from GitHub events data about the open-source world, including GitHub Data Explorer questions, repository analytics, developer analytics, project comparisons, rankings, collections, technical field trends, ecosystem research, and open-source technology selection.
---

# OSSInsight

Use OSSInsight for GitHub events data evidence: natural-language data exploration, repository/developer analytics, collection rankings, project comparison, ecosystem research, and open-source technology selection.

## Workflow

1. For live data, use the bundled scripts as the query interface.
2. Use `scripts/ossinsight_explorer.py` for broad natural-language analysis, project comparison, ecosystem discovery, and technology selection questions.
3. Use `scripts/ossinsight_call.py` for detailed fixed metrics from the reference tree, such as trends, rankings, stargazers, issue creators, and pull request creators.
4. Keep Explorer questions under 200 characters. For large comparisons, split the request into smaller batches, then merge the returned rows in the answer.

## Reference Tree

```text
references/
├── trends/
│   └── list-trending-repos.md - find recently hot repos by language/period; returns repo, language, description, stars, forks, PRs, pushes, score, contributors, collections.
├── collections/
│   ├── list-collections.md - discover collection IDs/names for technical fields before collection ranking calls.
│   ├── list-hot-collections.md - find hot technical fields and their leading repos with current/past rank movement.
│   ├── list-repos-of-collection.md - expand one collection ID into its member repositories.
│   ├── collection-repo-ranking-by-stars.md - compare repos in a field by recent star growth, rank, previous rank, and total stars.
│   ├── collection-repo-ranking-by-issues.md - compare repos in a field by recent issue activity and rank movement.
│   └── collection-repo-ranking-by-prs.md - compare repos in a field by recent pull request activity and rank movement.
├── stargazers/
│   ├── stargazers-history.md - show cumulative star trend for one repo by day/week/month.
│   ├── list-countries-of-stargazers.md - show where a repo's stargazers are located; returns country, count, percentage.
│   └── list-organizations-of-stargazers.md - show which organizations a repo's stargazers belong to; returns org, count, percentage.
├── issue-creators/
│   ├── list-issue-creators.md - identify top issue reporters for one repo; returns user, issue count, first issue time.
│   ├── issue-creators-history.md - show issue creator count trend for one repo by day/week/month.
│   ├── list-countries-of-issue-creators.md - show issue creator geographic distribution; returns country, count, percentage.
│   └── list-organizations-of-issue-creators.md - show organizations creating issues; useful for demand/adoption signals.
├── pull-request-creators/
│   ├── list-pull-request-creators.md - identify top PR contributors for one repo; returns user, PR count, first PR/merge time.
│   ├── pull-request-creators-history.md - show PR contributor count trend for one repo by day/week/month.
│   ├── list-countries-of-pr-creators.md - show PR contributor geographic distribution; returns country, count, percentage.
│   └── list-organizations-of-pr-creators.md - show organizations contributing PRs; useful for company/community participation.
└── explorer/
    └── ask.md - ask short natural-language questions that fixed APIs cannot express; returns summary, assumptions, SQL, rows, metadata.
```
