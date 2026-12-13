---
name: azure-kusto
description: 'Write Kusto Query Language (KQL) for Azure Data Explorer. Use for telemetry investigations, time windows, joins, aggregations or unexpected query cardinality.'
zh_description: "在 Azure Data Explorer 中编写可验证的 KQL，分析遥测、聚合和关联数据。"
version: "1.0.1"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-kusto/SKILL.md"
license: "MIT"
tags: ["azure", "kql", "telemetry"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Azure Kusto

## When to use

Use for authorized Azure Data Explorer analysis. Identify the cluster, database, tables
and time interval. Use read-only KQL with a bounded scan.

## Workflow

1. Inspect schema and timestamp semantics before querying. Check whether data volume,
   retention, ingestion delay or sampling affect the window.

2. Filter by time and selective columns near the start, then project only fields needed
   by the investigation. Begin with aggregates instead of unrestricted row dumps.

3. Validate one side of a join at a time. Check key types, duplication and time
   alignment before explaining a correlation.

4. Keep user-provided values separate from query text when the host supports query
   parameters. Limit result rows and avoid exposing unrelated tenant or user
   identifiers.

5. Compare with a known time window or control cohort and explain which result follows
   from the query. Leave administrative commands to a separately authorized operation.

## Choose the path

| Situation | Action |
| --- | --- |
| Time-series change | Summarize counts or percentiles with a fixed `bin` interval. |
| Schema unknown | Use scoped schema inspection and a small projection. |
| Cross-source join | Confirm both scopes and make duplicate handling explicit. |

## Example

Example for a table named `Requests` with `Timestamp` and `StatusCode`: `Requests |
where Timestamp > ago(1h) | summarize Errors=countif(StatusCode >= 500), Total=count()
by bin(Timestamp, 5m) | order by Timestamp asc`. Adapt column names after inspecting
schema.

```kusto
Requests
| where Timestamp > ago(1h)
| summarize Errors = countif(StatusCode >= 500), Total = count() by bin(Timestamp, 5m)
| order by Timestamp asc
```

## Check whether a join inflated the incident count

Use a small literal dataset before running a wide telemetry query.
This example intentionally has two owner events for one request.

```kusto
let Requests = datatable(id:string, elapsed:long) ["a", 120, "b", 80];
let Owners = datatable(id:string, team:string) ["a", "red", "a", "blue"];
Requests
| join kind=leftouter (Owners) on id
| summarize rows=count(), total=sum(elapsed) by id
```

The joined rows for `a` sum to 240 although the request took 120.
The unmatched request `b` still contributes 80. Decide whether the
question counts requests, assignments or ownership at event time.
If one owner per request is intended, establish a deterministic choice
from timestamps and an explicit tie breaker before joining. Confirm
the resulting request count and duration total against the unjoined
population. Apply tenant and time filters on both sides for live data.

## Verify the result

- Check the time coverage and row counts of the selected population.
- Test zero-data behavior and compare observed time buckets with the source.
- Include query, assumption, scope and units in the result.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-kusto/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Kusto Query Language reference](https://learn.microsoft.com/kusto/query/)
