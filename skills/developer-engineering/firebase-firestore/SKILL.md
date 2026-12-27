---
name: firebase-firestore
description: 'Use when modeling Firebase Cloud Firestore documents or diagnosing missing query results, cursor pagination, compound indexes and transaction retries.'
zh_description: "设计 Firestore 文档与查询，排查游标分页遗漏、复合索引、事务重试和模拟器差异。"
version: "1.0.0"
author: "Google LLC and local curators"
source: "github:firebase/agent-skills"
source_url: "https://github.com/firebase/agent-skills/blob/0cda37b501bfe644b95e821bbf872de4f6efe820/skills/firebase-firestore/SKILL.md"
license: "Apache-2.0"
tags: ["firebase", "firestore", "pagination", "transactions"]
created_at: "2026-12-27"
updated_at: "2026-12-27"
quality: 4
complexity: "intermediate"
---

# Firebase Cloud Firestore

## When to use

Work on Cloud Firestore document layout, compound queries, indexes,
transactions and paginated reads. For a rules-only assessment use
`firebase-security-rules-auditor`. For Realtime Database or Data Connect,
identify that service's actual client and query model first.

## Establish the contract

Record the database ID, edition, SDK, emulator endpoint and calling identity.
Check whether the path uses a client SDK or a trusted server SDK.
A successful privileged read cannot demonstrate client authorization.
Use an isolated project ID for emulator tests and verify the client is
actually connected to that emulator before seeding any data.

Write down the primary read path before modeling documents.

| Access pattern | Design check |
| --- | --- |
| List tasks for a tenant | Use a scoped collection path or an explicit, authorized tenant filter. |
| Open one task | Preserve a stable document ID and a clear missing-document state. |
| Append a growing activity log | Evaluate a subcollection and plan explicit retention and cleanup. |
| Change a counter under contention | Measure retries and skew before introducing shards. |
| Delete an account | Inventory descendants. Removing a parent document does not cascade. |

## Workflow for unexpected query results

1. Capture the exact path, filters, order, limit and cursor.
   Include the field types and timezone of timestamps.
2. Reproduce with two principals in different tenants. Inspect whether
   the query itself satisfies the authorization rules.
3. Check for missing ordered fields and inconsistent types before
   assuming an index is corrupt. Ordering by a field excludes documents
   without that field.
4. If the service requests a composite index, compare the field order
   and collection scope to version-controlled index definitions.
   Prepare a focused change and record the required build status.
5. Use a cursor from the last returned document of the same query.
   Preserve the sort direction and all filter values on every page.
6. Reconcile unique IDs across pages using a fixed fixture. For a changing
   collection define whether updates can reorder results mid-session.

## Example — tied values at a page boundary

Seed the following documents with a common tenant and completed timestamps.
Treat the numbers as ordered test values. Use document ID ascending as
the explicit second ordering field.

| ID | Timestamp | Expected page with limit 2 |
| --- | --- | --- |
| a | 10 | 1 |
| b | 10 | 1 |
| c | 10 | 2 |
| d | 11 | 2 |

A timestamp-only cursor after 10 can omit c. A cursor after the snapshot
for b, using the complete ordering, should return c and d. For a serialized
cursor, preserve both ordered values and their original types. Restart
pagination if a filter changes. A cursor is never an authorization grant.

### Reproduce the cursor boundary offline

Use this local model to distinguish ordering mistakes from network failures.
It exercises the tie-breaker without access to a Firebase project.

```python
rows = sorted([(10, "b"), (11, "d"), (10, "c"), (10, "a")])
first = rows[:2]
bad = [row for row in rows if row[0] > first[-1][0]]
second = [row for row in rows if row > first[-1]][:2]
assert bad == [(11, "d")]
assert first + second == rows
```

Then test the same fixture in the selected SDK. The local example does
not cover index availability, database collation or rule evaluation.

## Transactions and retries

For a conditional reservation, read inventory and the operation receipt
before writing either. A repeated operation returns its recorded outcome.
Reject a reused identifier with different request details.
The transaction callback may run again. Keep emails, webhooks and
in-memory UI updates out of the callback. Publish a durable event in
the transaction if a subsequent delivery must survive process failure.

A batch fits independent writes that do not require a current read.
Test contention with two clients competing for one remaining item.
Assert a single winner and inspect the final stock and receipt documents.
Test offline behavior separately from a real permission denial.

## Verification

Run allowed and denied reads, empty pages, tied cursors, repeated requests
and a missing ordered field. Check a representative staging query if
authorized. Emulator success alone cannot prove a production index is ready.
Report the database, SDK, identity type, fixture and remaining limitations.
Do not publish rules, create a cloud database or deploy indexes merely
to investigate a read path.

See [query cursors](https://firebase.google.com/docs/firestore/query-data/query-cursors)
and [transaction retries](https://firebase.google.com/docs/firestore/manage-data/transactions).

Adapted from the [reviewed upstream skill](https://github.com/firebase/agent-skills/blob/0cda37b501bfe644b95e821bbf872de4f6efe820/skills/firebase-firestore/SKILL.md) under the
[upstream license](LICENSE.upstream.txt). This edition adds a local
worked example, failure cases and an independent verification procedure.
