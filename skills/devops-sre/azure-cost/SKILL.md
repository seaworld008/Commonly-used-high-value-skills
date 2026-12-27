---
name: azure-cost
description: 'Analyze historical Azure spend. Use when comparing bills or explaining cost changes by resource, meter, quantity and effective rate.'
zh_description: "分析 Azure 账单变化，按资源、计量项、用量和单价核对成本差额。"
version: "1.0.0"
author: "Microsoft and local curators"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/c41c3addb1be8594bdc092ec192dfbafcfa67994/.github/plugins/azure-cost/skills/cost-analysis/SKILL.md"
license: "MIT"
tags: ["azure", "cost", "billing", "finops"]
created_at: "2026-12-27"
updated_at: "2026-12-27"
quality: 4
complexity: "intermediate"
---

# Azure cost analysis

## When to use

Investigate a change in billed Azure usage or explain which workloads account
for a subscription's spend. Start from an authorized Cost Management view,
a user-provided export or an existing read-only integration.
Use `azure-kusto` for telemetry analysis after identifying the costly meter.
Keep infrastructure changes and purchases outside the investigation.

## Make the periods comparable

Write the comparison grain before querying. A subscription belongs to a
billing scope and a resource can move between groups during the period.

| Input | Required check |
| --- | --- |
| Scope | Same billing account, subscription set, exclusions and permissions |
| Dates | Equal complete intervals with a stated timezone and end convention |
| Cost basis | Actual for charged amounts, amortized for allocation across benefit periods |
| Currency | Separate subtotals per billing currency, no implicit conversion |
| Coverage | Export partitions, finalization status, late adjustments and missing days |
| Granularity | Meter, service, region and resource identifier when available |

Do not combine actual and amortized rows. Match costs to the same basis
as the control total. An invoice may include taxes or adjustments outside
the selected cost view. State the difference explicitly.

## Workflow

1. Read the schema and report the newest complete usage day. When the
   current month is incomplete, compare the same elapsed days or show
   the cost per covered day alongside the unadjusted totals.
2. Check for overlapping exports before aggregation. An identical amount
   alone does not identify a duplicate. Keep signed refunds and credits.
3. Reconcile each period to its scoped total. Store the unallocated
   amount separately when tags, group names or resource IDs are missing.
4. Group by service and meter first. Rank signed differences by absolute
   magnitude to surface both rising spend and offsets.
5. For the largest group, inspect resource changes, quantity, effective
   price and discount coverage. Keep purchase lines separate from usage.
6. Cross-check an inferred cause against deployment history, SKU changes
   or workload telemetry. Keep unverified explanations labeled.
7. Sum all group changes, including eliminated and newly created groups.
   Report the residual before recommending a change.

## Example — a higher bill despite a lower unit price

A single comparable compute meter rises from 100 units at 2.00 to 140
units at 1.80 in the same billing currency. Both periods have seven days.

```python
from decimal import Decimal as D

q0, q1 = D("100"), D("140")
p0, p1 = D("2.00"), D("1.80")
volume = (q1 - q0) * p0
price = q1 * (p1 - p0)
delta = q1 * p1 - q0 * p0
assert (volume, price, delta) == (D("80"), D("-28"), D("52"))
assert volume + price == delta
```

The lower effective rate offset 28 of the 80 increase from usage.
This decomposition allocates the interaction term to the rate change.
It assumes comparable units. Do not infer a unit rate from a zero
quantity, a blended group or an upfront commitment purchase.

### Reconcile offsetting items

A headline increase of 42 can hide both a new workload and a refund.

| Group | Prior | Current | Difference |
| --- | ---: | ---: | ---: |
| Compute | 200 | 252 | +52 |
| Retired storage | 20 | 0 | −20 |
| New bandwidth | 0 | 15 | +15 |
| Credit | 0 | −5 | −5 |
| Total | 220 | 262 | +42 |

If the scoped view reports 265, show an unexplained 3. Look for a
missing partition, unassigned subscription or charge type before
allocating it. Never proportionally spread an unknown difference just
to balance a report.

## Investigate exceptions

- For a newly appearing meter, show the entire new amount and check
  whether it replaced another meter. A zero baseline has no growth rate.
- For AKS shared nodes, separate allocated workloads from idle capacity.
  State whether allocation is measured or based on a documented proxy.
- For AI services, keep input, cached input and generated output distinct.
  Normalize meter units before comparing cost per request.
- For an unexplained drop, inspect the export watermark and query scope
  before reporting savings. A missing resource is not a zero-cost row.

## Deliver the reconciliation

Show periods, coverage, basis and currency, then the before/after amounts,
signed change, evidence, confidence and unresolved balance. Redact billing
IDs in shared reports. List the next observation that could change the
conclusion. Never promise savings from an untested utilization estimate.

Use Microsoft's [cost details field guide](https://learn.microsoft.com/en-us/azure/cost-management-billing/automate/understand-usage-details-fields)
to reconcile the export schema.

Adapted from the [reviewed upstream skill](https://github.com/microsoft/azure-skills/blob/c41c3addb1be8594bdc092ec192dfbafcfa67994/.github/plugins/azure-cost/skills/cost-analysis/SKILL.md) under the
[upstream license](LICENSE.upstream.txt). This edition adds a local
worked example, failure cases and an independent verification procedure.
