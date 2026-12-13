---
name: prisma-database-setup
description: 'Repair Prisma ORM connections for an existing database. Use when explicitly invoking this compatibility entry for schema, client generation or environment wiring.'
zh_description: "兼容既有 Prisma 数据库设置入口，将 ORM 配置和连接修复转到匹配版本的流程。"
version: "1.0.1"
author: "Prisma"
source: "github:prisma/skills"
source_url: "https://github.com/prisma/skills/blob/8bc720f16102b3acce16e789c027f19b26492e87/prisma-database-setup/SKILL.md"
license: "MIT"
tags: ["prisma", "database", "orm"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
disable-model-invocation: true
---

# Prisma Database Setup

## When to use

Use when the user or an existing workflow explicitly invokes `prisma-database-setup`.
The upstream replacement is `prisma-orm-setup`. If available, consult its version-matched instructions. Otherwise use
the project evidence and official setup guide below without installing another skill.

## Workflow

1. Read the manifest, lockfile, schema, Prisma config and client imports to identify the
   runtime and ORM major. Preserve a requested provider and an existing installed
   version during connection repair.

2. Check whether the target database already exists. If the user specifically needs a
   Prisma Postgres database, use `prisma-postgres-setup` for provisioning and return to
   ORM setup afterward.

3. Use the official setup recipe that supports the detected major and provider. Keep
   `DATABASE_URL` and runtime-specific connection options in the appropriate
   secret/config mechanism.

4. Run schema and generated-client checks using the project's scripts. Keep existing
   migration history and request scope intact, and examine migration plans before
   writes.

5. Perform a read-only smoke query from the application runtime. Distinguish CLI
   connectivity, client instantiation and query execution failures.

## Choose the path

| Situation | Action |
| --- | --- |
| Existing 6/7/8 project | Use compatible instructions and preserve its major. |
| Brand-new project | Check the current official defaults and supported providers. |
| ORM major upgrade | Use a separate migration plan when the user requests the upgrade. |

## Example

If a Prisma 7 app starts with a missing URL, inspect its configuration and runtime env
loading before changing packages or creating a resource. Confirm the intended connection
and run a harmless query.

```text
Inspect: package.json, lockfile, prisma.config and schema
Confirm: provider, Prisma ORM major, intended database and environment
Verify: installed Prisma schema check and a read-only application query
```

## Localize a connection mismatch

Start from the same workspace package as the failing application. Record
the resolved client import, schema location and variable names read by
the runtime. Keep secret values out of command output.

| Observation | Investigation |
| --- | --- |
| CLI validates but client import fails | Compare generated output location, package exports and the app's build artifact. |
| Local process connects but the deployed app fails | Compare runtime environment binding, network path and driver compatibility. |
| Connection succeeds but expected tables are absent | Confirm the database and schema identity before proposing migration work. |

A successful local query cannot establish deployed access. If the
request is only to restore connectivity, leave provisioning and schema
writes out of the repair. Check whether a code generation step would
overwrite tracked files before rerunning it.

## Verify the result

- Report selected provider, ORM major and verification method.
- Check schema and connection without printing secret values.
- Stop at verified connectivity if the user only asked to connect the database.

## References

- [Reviewed upstream](https://github.com/prisma/skills/blob/8bc720f16102b3acce16e789c027f19b26492e87/prisma-database-setup/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Prisma ORM setup replacement](https://github.com/prisma/skills/tree/main/prisma-orm-setup)
- [Prisma supported databases](https://www.prisma.io/docs/orm/supported-databases)
