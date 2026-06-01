# OSSInsight 技能 🚀

一个 GitHub Copilot 技能，利用 OSSInsight 的全面 GitHub 事件数据，提供关于开源生态的强大洞察。

## 概述

此技能支持自然语言查询 GitHub 数据，提供以下功能：

- **仓库分析**：趋势仓库、星标增长、分叉趋势
- **开发者分析**：顶级贡献者、问题提交者、拉取请求提交者
- **生态研究**：基于集合的仓库排名、技术趋势
- **项目对比**：相似项目的并排分析
- **地理位置洞察**：开发者和贡献者的地理位置分布
- **组织分析**：公司参与度和贡献情况

## 快速开始

### 基础查询

```
"这个月 Python 中有哪些热门仓库？"
"显示机器学习集合中排名前几的仓库"
"tensorflow 的 Star 用户来自哪些地区？"
"哪些公司在为 kubernetes 做贡献？"
```

### 高级查询

```
"对比 React、Vue 和 Angular 过去三个月的 Star 增长"
"显示在 Web3 生态中贡献 PR 的组织"
"DevOps 集合中哪个项目的问题活动最频繁？"
```

## 工作原理

该技能使用两个主要脚本进行查询：

### 1. **浏览器** (`scripts/ossinsight_explorer.py`)
- 用于广泛的自然语言分析
- 最适合发现和比较查询
- 处理项目比较、生态研究和技术选型
- **限制**：保持问题在 200 个字符以内；将较大的比较拆分为多个批次

### 2. **固定指标** (`scripts/ossinsight_call.py`)
- 用于从参考树中获取详细的特定指标
- 最适合精确查询趋势、排名和贡献者数据
- 返回包含排名和历史趋势的结构化数据

## 参考树

该技能通过以下类别提供对有组织数据的访问：

### 📈 趋势
- **list-trending-repos**：按语言和时期查找近期热门仓库
  - 返回：仓库名称、语言、描述、星标数、分叉数、PR 数、贡献者

### 📚 集合
探索技术领域及其领先项目：
- **list-collections**：发现可用的技术集合
- **list-hot-collections**：查找趋势集合及其排名变化
- **list-repos-of-collection**：查看特定集合中的所有仓库
- **collection-repo-ranking-by-stars**：按最近 Star 增长对比仓库
- **collection-repo-ranking-by-issues**：按问题活动对比仓库
- **collection-repo-ranking-by-prs**：按 PR 活动对比仓库

### ⭐ Star 用户分析
了解您项目的 Star 来自何处：
- **stargazers-history**：累积 Star 趋势（每日/每周/每月）
- **list-countries-of-stargazers**：Star 用户的地理分布
- **list-organizations-of-stargazers**：关注您项目的组织

### 📋 问题和 PR 分析
识别关键贡献者和活动模式：

**问题提交者：**
- **list-issue-creators**：排名前列的问题报告者及其活动统计
- **issue-creators-history**：问题提交者随时间的趋势
- **list-countries-of-issue-creators**：提交者的地理分布
- **list-organizations-of-issue-creators**：创建问题的组织

**拉取请求提交者：**
- **list-pull-request-creators**：排名前列的 PR 贡献者
- **pull-request-creators-history**：PR 贡献者随时间的趋势
- **list-countries-of-pr-creators**：贡献者的地理分布
- **list-organizations-of-pr-creators**：贡献 PR 的组织

### 🔍 浏览器
- **ask**：开放式自然语言问题
  - 返回：摘要、假设、SQL、数据行、元数据

## 使用示例

### 示例 1：趋势仓库
```
用户：这个月 Go 中有哪些热门仓库？
技能：使用 list-trending-repos 获取按最近活动排序的 Go 仓库
返回：仓库名称、语言、星标数、描述和活动评分
```

### 示例 2：集合比较
```
用户：显示 Web 框架集合中 Star 排名前 5 的仓库
技能：使用 collection-repo-ranking-by-stars
返回：包含 Star 增长、总星标和排名变化的排名
```

### 示例 3：Star 用户分布
```
用户：kubernetes 的 Star 用户来自哪些地方？
技能：使用 list-countries-of-stargazers
返回：按百分比的国家分布
```

### 示例 4：贡献者分析
```
用户：哪些公司为 python 做出最多贡献？
技能：使用 list-organizations-of-pr-creators
返回：组织、PR 数和参与指标
```

## 工作流程

1. **分析问题**：确定是否需要浏览器（广泛分析）或固定指标（特定数据）
2. **选择合适的脚本**：
   - 发现/比较 → 使用浏览器
   - 特定指标 → 使用固定指标
3. **格式化查询**：保持浏览器查询在 200 个字符以内
4. **处理结果**：对于大规模比较，将请求分批进行并合并结果
5. **呈现洞察**：提供背景和可行性建议

## 功能特性

✅ **实时 GitHub 数据** - 访问全面的 GitHub 事件数据库
✅ **多维分析** - 仓库、开发者和生态视角
✅ **灵活查询** - 自然语言和结构化指标
✅ **比较分析** - 比较多个项目的趋势
✅ **地理位置洞察** - 了解全球开发者分布
✅ **趋势发现** - 发现新兴项目和技术
✅ **生态研究** - 探索关系和分类

## 限制条件

- 浏览器问题应在 200 个字符以内以获得最佳效果
- 对于大规模比较，将请求拆分为较小的批次
- 数据反映 GitHub 事件；实时更新可能有轻微延迟
- 某些指标需要指定语言或集合上下文

## 技术细节

- **编程语言**：Python
- **数据源**：OSSInsight GitHub 事件数据库
- **查询界面**：自然语言处理 + 结构化 API
- **输出格式**：包含结构化元数据的 JSON

## 贡献

改进此技能的方法：
1. 用各种查询模式进行测试
2. 报告特定仓库或查询的问题
3. 建议新的分析维度

## 相关资源

- [OSSInsight](https://ossinsight.io/) - 主平台
- [GitHub GraphQL API](https://docs.github.com/en/graphql) - 底层数据源
- [参考树](./SKILL.md#参考树) - 完整 API 文档

---

**有问题？** 打开一个 issue 或参考 [SKILL.md](./SKILL.md) 以获取详细的技术文档。
