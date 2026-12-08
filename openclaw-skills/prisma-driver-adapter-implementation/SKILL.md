---
name: prisma-driver-adapter-implementation
description: 'Implement or repair Prisma SQL driver adapters with correct query mapping, connection ownership, transaction lifecycle, and error handling.'
zh_description: "实现或修复 Prisma SQL 驱动适配器，验证映射、连接所有权、事务和错误处理。"
version: "1.0.0"
author: "Prisma"
source: "github:prisma/skills"
source_url: "https://github.com/prisma/skills/blob/8bc720f16102b3acce16e789c027f19b26492e87/prisma-driver-adapter-implementation/SKILL.md"
license: "MIT"
tags: ["prisma", "driver-adapter", "transactions"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# Prisma Driver Adapter Implementation

## When to use

Use for developing a SQL driver adapter or repairing adapter semantics. Inspect
`@prisma/driver-adapter-utils` and the adapter implementation at the target Prisma
version, especially before applying a Prisma 7 example elsewhere.

## Workflow

1. Map parameter types, nullable results, column order, native numeric precision and
   affected-row counts. Bind values through the driver and keep query semantics intact.

2. Give each transaction a dedicated connection. Start and configure isolation on that
   connection and release it exactly once on every terminal path, including setup
   failure.

3. Follow the target version's transaction contract. In the reviewed Prisma 7 SQL
   contract, Prisma can drive SQL commit/rollback through `executeRaw`, while the
   callbacks clean up resources. Avoid duplicate terminal SQL.

4. Implement optional savepoint methods only when the database and adapter contract
   support them. Keep nested transaction state on the connection and validate or quote
   generated identifiers.

5. Map driver errors to the reviewed Prisma adapter contract and retain original
   code/message for diagnostics without leaking secret or query parameters to
   application logs.

## Choose the path

| Situation | Action |
| --- | --- |
| Pooling failure | Test acquisition and partial initialization cleanup. |
| Transaction concurrency | Prove two concurrent transactions have distinct connection ownership. |
| Error case | Exercise constraint violation or timeout and verify mapped plus original diagnostic fields. |

## Example

Use an integration database to start two transactions concurrently. Force one to roll
back and assert its connection is returned while the second transaction can still read
and commit independently.

```text
Transaction invariant:
  acquire connection A
  begin on A and execute statements on A
  follow the target version's SQL terminal sequence
  release A exactly once on success, rollback, or setup failure
```

## Verify the result

- Check result shape, empty rows, nulls and high-precision values.
- Exercise commit, rollback and setup failure resource closure.
- Test savepoints if implemented and validate migrations against the dedicated shadow
  database workflow.

## References

- [Reviewed upstream](https://github.com/prisma/skills/blob/8bc720f16102b3acce16e789c027f19b26492e87/prisma-driver-adapter-implementation/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Prisma ORM driver adapters](https://www.prisma.io/docs/orm/overview/databases/database-drivers)
