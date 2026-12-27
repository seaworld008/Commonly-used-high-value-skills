---
name: durable-objects
description: 'Use when designing or debugging Cloudflare Durable Objects for stateful Workers, per-key coordination, SQLite storage, alarms and WebSocket recovery.'
zh_description: "为 Cloudflare Durable Objects 设计状态分区、幂等写入、定时唤醒和连接恢复。"
version: "1.0.0"
author: "Cloudflare and local curators"
source: "github:cloudflare/skills"
source_url: "https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/durable-objects/SKILL.md"
license: "Apache-2.0"
tags: ["cloudflare", "workers", "coordination", "alarms"]
created_at: "2026-12-27"
updated_at: "2026-12-27"
quality: 4
complexity: "intermediate"
---

# Cloudflare Durable Objects

## When to use

Design or review a Worker that needs one consistency boundary for a room,
cart, seat, counter or other shared resource. Use `cloudflare-agents-sdk`
for an Agents SDK lifecycle, chat transport or agent workflow.
A plain stateless request handler does not require an object.

## Choose an identity

Start with the invariant. Two requests that can violate it must reach
the same authority, including retries and older clients during rollout.

| Requirement | Candidate key | Failure to test |
| --- | --- | --- |
| One writer per document | Tenant plus document ID | Repeated document IDs in separate tenants |
| Reserve the last seat | Event plus seat | Two users requesting the same seat |
| Coordinate a chat room | Tenant plus room | One unusually active room dominates load |
| Increment independent counts | Stable partition key | An aggregate read crosses partitions |

Verify authorization at the Worker boundary before deriving the object
name. Use an unambiguous encoding for multiple components. A binding
or object ID does not establish that a caller owns the resource.
Changing the name format can split live state. Plan migration explicitly.

## Workflow

1. Read the Worker configuration, class export, namespace binding,
   migration history, compatibility date and current storage backend.
2. Sketch the serialized operations. Keep a single critical transition
   in storage. Treat a suspension for an external service as a point
   at which another request can change the state.
3. Persist authoritative data. Rebuild disposable maps and connection
   indexes after eviction. Check startup without any warm memory.
4. For retries, persist an operation ID, a normalized request identity
   and the result in the same transaction as the state change.
5. Send remote notifications only after the durable transition. Use a
   durable outbox when delivery is required across process interruptions.
6. Verify the binding and migration in a local fixture before any
   authorized deployment. Never delete a class to fix a missing binding.

## Example — two requests for the last seat

The seat object holds the current owner and a receipt per operation.
The following describes an atomic local transition. It performs no network I/O.

```text
reserve(principal, operation, request):
    receipt = read(principal, operation)
    if receipt exists:
        if receipt.request differs from request: return conflict
        return receipt.result
    if seat has no owner:
        set owner to principal
        result = reserved
    else:
        result = unavailable
    store receipt(principal, operation, request, result)
    return result
```

Test simultaneous requests by distinct principals. Expect exactly one
reservation. Lose the first response and retry the winner's operation.
Expect the stored response with no second reservation or notification.
Reuse that operation ID with a different payload and expect a conflict.
Define a receipt retention window at least as long as the retry contract.

### Verify the receipt key locally

For a SQLite-backed object, the key must distinguish callers sharing the
same seat. Try this schema in a disposable, in-memory database.

```sql
CREATE TABLE receipt (
  principal TEXT NOT NULL,
  operation TEXT NOT NULL,
  request TEXT NOT NULL,
  outcome TEXT NOT NULL,
  PRIMARY KEY (principal, operation)
);
INSERT INTO receipt VALUES ('alice', '1', 'A', 'reserved');
INSERT INTO receipt VALUES ('bob', '1', 'A', 'unavailable');
SELECT outcome FROM receipt WHERE principal = 'alice' AND operation = '1';
```

A second plain insert for Alice and operation 1 must fail, even for
request B. Never overwrite that receipt with an upsert. This schema
covers deduplication only. The seat change and insert still have to share
one transaction and the caller must verify the recorded request.

## Alarms and reconnection

One object has a single scheduled alarm. For multiple deadlines, keep a
durable queue and schedule the earliest item. Drain a bounded batch, then
schedule the next deadline. Treat each delivery as potentially repeated.
Test an earlier deadline inserted while the queue is already nonempty.

For WebSocket hibernation, rebuild per-connection context after wakeup.
Disconnect a client mid-broadcast. Remaining clients should still receive
the update and a reconnecting client must be able to recover missed state.

## Verification

- Recreate the object between write and retry. Verify stored receipts.
- Check a rejected call cannot read another tenant's cached result.
- Delay an outbound request and deliver another mutation during the delay.
- Measure hot-object latency before sharding. Document how a split
  changes consistency and how existing names remain reachable.

Confirm the installed runtime against the [coordination rules](https://developers.cloudflare.com/durable-objects/best-practices/rules-of-durable-objects/)
and [alarm semantics](https://developers.cloudflare.com/durable-objects/api/alarms/).

Adapted from the [reviewed upstream skill](https://github.com/cloudflare/skills/blob/632f781b4a1f889050af7dbf70e83375135ba1ad/skills/durable-objects/SKILL.md) under the
[upstream license](LICENSE.upstream.txt). This edition adds a local
worked example, failure cases and an independent verification procedure.
