---
name: prisma-postgres-setup
description: 'Connect an app to Prisma Postgres. Use when selecting, reusing or provisioning a Prisma-hosted PostgreSQL database with the current driver or ORM.'
zh_description: "复用或开通 Prisma Postgres，保留项目选定的 ORM 或驱动并验证应用连接。"
version: "1.0.1"
author: "Prisma"
source: "github:prisma/skills"
source_url: "https://github.com/prisma/skills/blob/8bc720f16102b3acce16e789c027f19b26492e87/prisma-postgres-setup/SKILL.md"
license: "MIT"
tags: ["prisma", "postgres", "connectivity"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Prisma Postgres Setup

## When to use

Use when Prisma Postgres is the requested or selected provider and a database connection
is missing or needs repair. Identify account, project, region and target deployment
environment first.

## Workflow

1. Inspect declared database variables and integration metadata without printing values.
   Check whether the app already points to a usable database in the intended
   environment.

2. Reuse an authorized resource when possible. If provisioning is needed, distinguish a
   temporary development instance from a durable project and use the approved official
   integration.

3. Confirm availability, ownership, retention and expiry with current Prisma
   documentation. Temporary unclaimed databases can be deleted and should not silently
   become production dependencies.

4. Connect the chosen ORM or driver through private environment configuration. Check
   connection kind, TLS and pooling requirements for the runtime and verify that shell
   and app both load the intended environment.

5. Use read-only checks such as `SELECT 1` through the application's stack. Route schema
   and ORM changes to the version-matched setup workflow.

## Choose the path

| Situation | Action |
| --- | --- |
| Existing DB | Confirm project, region and connection settings and reuse it. |
| Prototype | Record temporary expiry and ownership/claim options. |
| Deployment | Use a durable owned database and verify environment-specific secrets. |

## Example

If the application fails to connect but the hosting integration already exposes a DB
variable, compare the deployment target and runtime env loading before provisioning a
duplicate.

```sql
SELECT 1 AS connected;
```

## Decide whether another database is necessary

An app may already have a working database in a different environment.
Identify the project, environment, database owner and region from
non-secret metadata. Match the requested lifecycle before choosing an
existing resource or proposing one.

| Scenario | Decision |
| --- | --- |
| A preview needs temporary storage | Confirm isolation, expiration and cleanup ownership before provisioning. |
| An existing application loses connectivity | Compare the runtime binding and driver requirements before replacing anything. |
| A new service joins an existing project | Check schema ownership, access scope and independent migration needs. |

After binding the connection, run a read-only probe in the application
environment. A constant query proves reachability but says little about
the intended schema. Verify a permitted application read separately and
report either test's limitations. Keep connection strings out of logs,
screenshots and source control.

During a preview refresh, compare the database identifier before and after reconnecting. If it changed, verify which instance contains the intended fixture and which one should expire.

## Verify the result

- Record resource identity and connection confirmation without credentials.
- Report temporary database expiry and who owns follow-up.
- Verify production connectivity using an authorized safe query.

## References

- [Reviewed upstream](https://github.com/prisma/skills/blob/8bc720f16102b3acce16e789c027f19b26492e87/prisma-postgres-setup/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Prisma Postgres documentation](https://www.prisma.io/docs/postgres)
