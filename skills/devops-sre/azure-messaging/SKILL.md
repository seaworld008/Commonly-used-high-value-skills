---
name: azure-messaging
description: 'Diagnose Azure Service Bus or Event Hubs consumers. Use when messages repeat, partitions lag, locks expire, checkpoints stall or SDK connections fail.'
zh_description: "排查 Azure Event Hubs 与 Service Bus 的连接、认证、消费和可靠性问题。"
version: "1.0.1"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-messaging/SKILL.md"
license: "MIT"
tags: ["azure", "messaging", "service-bus"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Azure Messaging

## When to use

Use for Azure Service Bus or Event Hubs. Identify which service, namespace, entity,
SDK/runtime version and operation are involved before selecting troubleshooting steps.

## Workflow

1. Separate network and authorization from messaging semantics. Confirm endpoint,
   transport, DNS routing and data-plane permissions for the role that fails.

2. Inspect sanitized exception type and tracking ID. Check whether failures occur on
   send, receive, settlement, checkpoint or subscription filtering.

3. For Service Bus, check lock duration, delivery count and dead-letter reason. Use a
   controlled message to validate idempotency and retry or settlement behavior.

4. For Event Hubs, verify consumer group, checkpoint store rights, partition ownership
   and lag. Compare partition progress without resetting offsets by default.

5. Test changes in an isolated queue or group. Record expected delivery behavior and
   include a failure or retry case before declaring recovery.

## Choose the path

| Situation | Action |
| --- | --- |
| Duplicate handling | Check consumer deduplication and repeat-safe side effects. |
| Messages never received | Compare entity, subscription or consumer group and filter settings. |
| Intermittent connection | Check transport, network path and retry budget. |

## Example

If downstream work exceeds a Service Bus message lock, reproduce with an isolated queue
and controlled latency. Verify lock renewal or a shorter processing path before
increasing concurrency.

```text
Service Bus receipt: delivery count, lock duration, dead-letter reason
Event Hubs receipt: partition, consumer group, checkpoint age, lag
Acceptance: process a fixture twice and verify one intended downstream effect
```

## Distinguish duplicate work from duplicate delivery

Trace a synthetic event with a stable business ID. Keep the producer
attempt, broker delivery and durable side effect as separate observations.
A consumer may complete its write and then fail before recording progress.

| Symptom | Evidence to compare |
| --- | --- |
| Service Bus message returns | Delivery count, processing duration, lock renewal and settlement outcome. |
| Event Hubs partition replays | Partition and offset, last persisted checkpoint, owner changes and restart time. |
| Distinct broker records carry one business ID | Producer retries and the idempotency key used by the receiver. |

In a disposable test consumer, interrupt processing after writing the
result and before confirming progress. Restart and verify that replay
does not duplicate the business effect. Keep the production consumer
group, dead-letter queue and checkpoints untouched during diagnosis.

A useful duplicate-delivery assertion checks one committed result for two processing attempts on the same business key.

## Verify the result

- Keep message payloads and credentials out of logs.
- Record entity scope, retry configuration and representative error IDs.
- Avoid purging entities or resetting production offsets during diagnosis.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/azure-messaging/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Azure Service Bus documentation](https://learn.microsoft.com/azure/service-bus-messaging/)
- [Azure Event Hubs documentation](https://learn.microsoft.com/azure/event-hubs/)
