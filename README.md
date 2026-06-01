# OSSInsight Skill 🚀

A GitHub Copilot skill that provides powerful insights into the open-source ecosystem using OSSInsight's comprehensive GitHub events data.

## Overview

This skill enables natural-language queries about GitHub data, offering:

- **Repository Analytics**: Trending repositories, star growth, fork trends
- **Developer Analytics**: Top contributors, issue creators, pull request creators
- **Ecosystem Research**: Collection-based repo rankings, technology trends
- **Project Comparison**: Side-by-side analysis of similar projects
- **Geographic Insights**: Developer and contributor distribution by location
- **Organization Analysis**: Company participation and contributions

## Quick Start

### Basic Queries

```
"Which are the trending Python repositories this month?"
"Show me the top repositories in the machine learning collection"
"Where are the stargazers of tensorflow located?"
"Which companies are contributing to kubernetes?"
```

### Advanced Queries

```
"Compare star growth between React, Vue, and Angular over the last 3 months"
"Show me organizations contributing PRs to the web3 ecosystem"
"Which projects have the most issue activity in the DevOps collection?"
```

## How It Works

The skill uses two primary scripts for querying:

### 1. **Explorer** (`scripts/ossinsight_explorer.py`)
- For broad, natural-language analysis
- Best for discovery and comparative queries
- Handles project comparisons, ecosystem research, and technology selection
- **Limit**: Keep questions under 200 characters; split larger comparisons into batches

### 2. **Fixed Metrics** (`scripts/ossinsight_call.py`)
- For detailed, specific metrics from the reference tree
- Best for precise queries about trends, rankings, and contributor data
- Returns structured data with rankings and historical trends

## Reference Tree

The skill provides access to organized data through these categories:

### 📈 Trends
- **list-trending-repos**: Find recently hot repositories by language and period
  - Returns: repo name, language, description, stars, forks, PRs, contributors

### 📚 Collections
Explore technical fields and their leading projects:
- **list-collections**: Discover available technical collections
- **list-hot-collections**: Find trending collections with rank movements
- **list-repos-of-collection**: View all repos in a specific collection
- **collection-repo-ranking-by-stars**: Compare repos by recent star growth
- **collection-repo-ranking-by-issues**: Compare repos by issue activity
- **collection-repo-ranking-by-prs**: Compare repos by PR activity

### ⭐ Stargazer Analytics
Understand where your project's stars come from:
- **stargazers-history**: Cumulative star trends (daily/weekly/monthly)
- **list-countries-of-stargazers**: Geographic distribution of stargazers
- **list-organizations-of-stargazers**: Organizations watching your project

### 📋 Issue & PR Analytics
Identify key contributors and activity patterns:

**Issue Creators:**
- **list-issue-creators**: Top issue reporters with activity counts
- **issue-creators-history**: Issue creator trends over time
- **list-countries-of-issue-creators**: Geographic distribution
- **list-organizations-of-issue-creators**: Organizations creating issues

**Pull Request Creators:**
- **list-pull-request-creators**: Top PR contributors
- **pull-request-creators-history**: PR contributor trends
- **list-countries-of-pr-creators**: Geographic distribution of contributors
- **list-organizations-of-pr-creators**: Organizations contributing PRs

### 🔍 Explorer
- **ask**: Open-ended natural-language questions
  - Returns: summary, assumptions, SQL, data rows, metadata

## Usage Examples

### Example 1: Trending Repositories
```
User: "What are the trending repositories in Go this month?"
Skill: Uses list-trending-repos to fetch Go repos sorted by recent activity
Returns: Repository name, language, stars, description, and activity score
```

### Example 2: Collection Comparison
```
User: "Show me the top 5 repositories in the web framework collection by stars"
Skill: Uses collection-repo-ranking-by-stars
Returns: Rankings with star growth, total stars, and rank movements
```

### Example 3: Stargazer Distribution
```
User: "Where are the stargazers of kubernetes coming from?"
Skill: Uses list-countries-of-stargazers
Returns: Country distribution with percentages
```

### Example 4: Contributor Analysis
```
User: "Which companies are contributing most to python?"
Skill: Uses list-organizations-of-pr-creators
Returns: Organizations, PR counts, and participation metrics
```

## Workflow

1. **Analyze the question**: Determine if it requires explorer (broad analysis) or fixed metrics (specific data)
2. **Select the right script**: 
   - For discovery/comparison → use Explorer
   - For specific metrics → use Fixed Metrics
3. **Format the query**: Keep explorer queries under 200 characters
4. **Process results**: For large comparisons, batch requests and merge results
5. **Present insights**: Provide context and actionable findings

## Features

✅ **Real-time GitHub data** - Access to comprehensive GitHub events database
✅ **Multi-dimensional analysis** - Repository, developer, and ecosystem views
✅ **Flexible querying** - Both natural language and structured metrics
✅ **Comparative analysis** - Compare trends across multiple projects
✅ **Geographic insights** - Understand global developer distribution
✅ **Trend discovery** - Find emerging projects and technologies
✅ **Ecosystem research** - Explore relationships and categories

## Limitations

- Explorer questions should be under 200 characters for best results
- For large-scale comparisons, split requests into smaller batches
- Data reflects GitHub events; may have slight delays in real-time updates
- Some metrics require specifying language or collection context

## Technical Details

- **Language**: Python
- **Data Source**: OSSInsight GitHub Events Database
- **Query Interface**: Natural language processing + structured API
- **Output Format**: JSON with structured metadata

## Contributing

To improve this skill:
1. Test with various query patterns
2. Report issues with specific repositories or queries
3. Suggest new analysis dimensions

## Resources

- [OSSInsight](https://ossinsight.io/) - Main platform
- [GitHub GraphQL API](https://docs.github.com/en/graphql) - Underlying data source
- [Reference Tree](./SKILL.md#reference-tree) - Complete API documentation

## License

This skill is provided as-is for use with GitHub Copilot.

---

**Questions?** Open an issue or refer to the [SKILL.md](./SKILL.md) for detailed technical documentation.
