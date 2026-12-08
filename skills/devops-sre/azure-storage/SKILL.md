---
name: azure-storage
description: 'Choose, access, and troubleshoot Azure Blob, Files, Queue, Table, and Data Lake Storage.'
zh_description: "选型并排查 Azure Blob、Files、Queue、Table 和 Data Lake 存储。"
version: "1.0.0"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-storage/SKILL.md"
license: "MIT"
tags: ["azure", "storage", "rbac"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# Azure Storage

## When to use

Use for Azure Storage service selection, configuration, operations and troubleshooting.
Establish the workload's consistency, access pattern, durability, latency and cost
requirements.

## Workflow

1. Identify account, region, service and container/share/table. Select the relevant
   data-plane identity and check network path, private endpoint and DNS.

2. Pick the service by data model. Keep object storage, shared filesystem, queue
   messages and key-value tables distinct in the design.

3. Choose redundancy and access tier with the actual service and account type. Include
   minimum retention, retrieval latency, rehydration and transaction fees when comparing
   archival options.

4. Prefer managed identity and narrowly scoped RBAC. If a downstream workflow requires a
   temporary delegated URL, scope it to object, permission and time and keep it out of
   output.

5. Use read-only listing to confirm scope before a write. For migration or cleanup, use
   a fixture or dry run first and compare object counts, properties and integrity.

## Choose the path

| Situation | Action |
| --- | --- |
| Blob / Data Lake | Object workloads, lifecycle management and analytics namespaces. |
| Azure Files | File shares accessed through supported file protocols. |
| Queue / Table | Simple asynchronous messages or partitioned key-value access. |

## Example

For a blob expected to be retrievable immediately, choose a tier compatible with the
latency target. If archive is feasible, test rehydration time and cost on a fixture
before planning lifecycle rules.

```bash
az storage container list --account-name "<test-account>" --auth-mode login --output table
```

## Verify the result

- Verify an authorized read and any requested write with a purpose-built fixture.
- Confirm target account, redundancy and expected retention.
- Cite current service-specific pricing or limits when a decision depends on them.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-storage/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Azure Storage documentation](https://learn.microsoft.com/azure/storage/)
