---
name: azure-cloud-migrate
description: 'Plan migration to Azure. Use when moving an on-premises or other cloud workload and assessing dependencies, data transfer, cutover or rollback.'
zh_description: "规划从其他云或本地迁移至 Azure 的评估、服务映射、切换和回退。"
version: "1.0.1"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-cloud-migrate/SKILL.md"
license: "MIT"
tags: ["azure", "migration", "architecture"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Azure Cloud Migrate

## When to use

Use for an explicit migration into Azure. Identify workload owner, current source
environment, migration goals, downtime tolerance and contractual limits.

## Workflow

1. Inventory workloads, data stores, message flows, identities, external integrations,
   certificates and operational jobs. Separate confirmed dependencies from assumptions.

2. Choose a migration strategy per component. Preserve protocol, capacity, availability,
   compliance and workload behavior before naming an Azure substitute.

3. Plan environment setup, connectivity and data transfer. Define reconciliation checks
   and how to handle writes during replication or cutover.

4. Sequence migration waves with fixture, pilot and acceptance gates. Assign a cutover
   owner, measurable success targets and a rollback trigger with decision time.

5. Plan post-cutover monitoring, cost review and source decommissioning separately. Keep
   the old system recoverable until the owner's acceptance conditions are met.

## Choose the path

| Situation | Action |
| --- | --- |
| Rehost | Preserve workload behavior and benchmark capacity. |
| Replatform | Validate provider differences and migration tooling with a pilot. |
| Refactor | Make changes small enough to validate and roll back per component. |

## Example

For an API with a database, run a migration rehearsal against a synthetic environment.
Compare row counts, application invariants and recovery time, then define what happens
to source writes during the final switch.

```text
Wave: API and database pilot
Cutover trigger: checked sync lag and matched application invariants
Decision owner: service lead
Rollback trigger: health or latency threshold exceeded
Reconciliation: source/target row count and a sampled business total
```

## Rehearse a stateful cutover

For a queue-backed service, draw the write path from producer to database
and identify which side may acknowledge writes at each stage. Measure
replication lag with a synthetic sequence number and check duplicate
handling when consumers reconnect.

| Phase | Evidence for proceeding |
| --- | --- |
| Initial copy | Partition counts and sampled checksums agree at a known watermark. |
| Catch-up | The remaining delta fits the allowed interruption window at the measured replay rate. |
| Switch | A test write is readable on the destination and processed exactly as intended. |
| Backout | The source can account for writes accepted since the switch. |

After the first destination-only write, reverting DNS may lose data.
Specify who reconciles the delta and how the team verifies the final
watermark. A migration assessment can document this rehearsal without
moving customer data or switching traffic.

Record the last safe rollback point on the timeline and the business owner who can accept a longer interruption.

## Verify the result

- Document RTO/RPO or list them as decisions if unknown.
- Map dependencies to tests and owners.
- Tie source retirement to evidence rather than the cutover date alone.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-cloud-migrate/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Azure Cloud Adoption Framework migrate methodology](https://learn.microsoft.com/azure/cloud-adoption-framework/migrate/)
