---
name: azure-enterprise-infra-planner
description: 'Plan enterprise Azure infrastructure with landing zones, network topology, identity, governance, and disaster recovery.'
zh_description: "规划 Azure 企业基础设施，包括登陆区、网络拓扑、身份、治理与灾备。"
version: "1.0.0"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-enterprise-infra-planner/SKILL.md"
license: "MIT"
tags: ["azure", "landing-zone", "architecture"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# Azure Enterprise Infra Planner

## When to use

Use for platform or shared infrastructure design across subscriptions, regions or
workloads. Fit the solution to the organization's Azure tenant and landing-zone
standards.

## Workflow

1. Gather governance, network address space, region, identity, service ownership and
   availability requirements. Mark existing central services that should be reused.

2. Map management groups, subscriptions and resource groups to ownership and policy
   boundaries. Define the infrastructure deployment identity and runtime identities
   separately.

3. Draw network routing, DNS resolution, private endpoints and ingress/egress. Verify
   how on-premises, workload and shared-service networks communicate.

4. Specify logging, backup, restore, resource locks, policy enforcement, budgets and
   failure-domain handling. Identify what each team monitors or owns.

5. Produce an implementation-ready Bicep or Terraform plan when requested. Separate
   shared platform infrastructure from per-app deployment and document dependencies and
   rollback.

## Choose the path

| Situation | Action |
| --- | --- |
| Hub-and-spoke | Validate peering, DNS, route ownership and centralized egress. |
| Regional recovery | Map replicated state, routing failover, tests and RTO/RPO. |
| Existing app-centric azd project | Use `azure-prepare` for the application deployment contract. |

## Example

For private workloads across two regions, confirm DNS zone links and routability from
both locations. Rehearse restoration and client failover before treating replication
metrics as a recovery proof.

```text
Shared: hub VNet, private DNS, log workspace
Workload: spoke VNet, workload identity, private endpoints
Dependency: DNS zone links before activating private service access
Acceptance: verify name resolution and equivalent access from pilot spokes
```

## Verify the result

- Record trust boundaries and effective policy scope.
- Compare a capacity and cost estimate against assumptions.
- Verify the rollout order avoids circular dependencies across subscriptions.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-enterprise-infra-planner/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Azure landing zones](https://learn.microsoft.com/azure/cloud-adoption-framework/ready/landing-zone/)
