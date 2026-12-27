---
name: write-swift
description: 'Write or migrate Swift code. Use when diagnosing Swift 6 concurrency errors, actor reentrancy, Sendable boundaries, stale async results and ownership issues.'
zh_description: "编写和迁移 Swift 代码，排查 Swift 并发、Actor 隔离、旧请求覆盖与对象生命周期问题。"
version: "1.0.0"
author: "Emil Kowalski and local curators"
source: "github:emilkowalski/skills"
source_url: "https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/write-swift/SKILL.md"
license: "MIT"
tags: ["swift", "concurrency", "sendable", "actor"]
created_at: "2026-12-27"
updated_at: "2026-12-27"
quality: 4
complexity: "intermediate"
---

# Write and migrate Swift

## When to use

Use this workflow for Swift language changes, actor isolation diagnostics,
value semantics, async cancellation or a migration to Swift 6 language mode.
For visual layout and iOS interaction patterns, start with `ios-design`.
For a network failure, reproduce the failing response before changing isolation.

## Establish the build contract

1. Record `swift --version`, the affected target and its deployment platforms.
2. Read the Swift language mode, default actor isolation and enabled upcoming
   features for that target. A compiler upgrade alone does not select them.
3. Reproduce the first diagnostic with the project's build command.
   Preserve its notes about the declaration, capture and receiving context.
4. Identify the owner of each mutable value. Mark suspension points where
   another operation could change that state.
5. Change the narrowest boundary and rebuild consumers of any public API.

| Symptom | First experiment |
| --- | --- |
| Captured mutable variable | Capture an immutable value or return a result to the parent task. |
| UI mutation outside isolation | Make the UI owner main-actor isolated and move pure work out of the UI path. |
| Value cannot cross actors | Pass a small immutable Sendable snapshot instead of a live model object. |
| Older search overwrites newer data | Validate a request identity after suspension, even if cancellation was requested. |
| Closure keeps a controller alive | Inspect the ownership cycle and the task's termination condition. |

## Example — discard obsolete results

A result can arrive after the next request even if both callbacks run on
one actor. Keep the comparison and the state change in one synchronous
actor operation. Use a fresh ticket for every start, including repeated text.

```swift
actor Results {
    private var latest = 0
    private(set) var rows: [String] = []

    func begin() -> Int {
        latest += 1
        return latest
    }

    func accept(_ value: [String], for ticket: Int) -> Bool {
        guard ticket == latest else { return false }
        rows = value
        return true
    }
}
```

After `let ticket = await results.begin()`, fetch outside the actor.
Check for cancellation, then await `results.accept(rows, for: ticket)`.
If start order must follow UI events, issue tickets on their owning
actor in event order before launching asynchronous work.

### Verify without a timing race

- Begin A, then B. Accept B first and require success.
- Deliver A last and require rejection. Read the rows and expect B.
- Repeat with identical query text and different payloads.
- A canceled view with no replacement request needs explicit invalidation.
  Advance the ticket in its lifecycle handler and test a late callback.
- Prefer a controllable test double to sleeps or random network delays.

### Exercise the actor in a command-line fixture

Save the actor definition in a scratch source file with this entry point.
Build with `swiftc -swift-version 6 -parse-as-library Probe.swift -o probe`
and run the fixture. Both guards must pass without sleeps or network I/O.

```swift
@main struct Probe {
    static func main() async {
        let model = Results()
        let a = await model.begin()
        let b = await model.begin()
        let accepted = await model.accept(["B"], for: b)
        let stale = await model.accept(["A"], for: a)
        let rows = await model.rows
        precondition(accepted && !stale && rows == ["B"])
    }
}
```

## Migration checks

For Swift Package Manager use the project's configured build and test
commands, such as `swift test --filter SearchTests`. For an Xcode app use
its existing scheme and destination. Check a release build if the change
depends on optimization. Preserve the package's supported compiler range.

Keep structured tasks scoped to their parent where possible. A detached
task needs its own ownership, error handling and cancellation strategy.
Do not introduce unchecked Sendable conformance to silence a warning.
Document the invariant and synchronization if a legacy adapter requires it.
Test persistence or serialization round trips after replacing a reference
model with a struct. Mutating a copy must not change the original.

## Sources

Consult the [Swift concurrency chapter](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/concurrency/)
and [migration guide](https://www.swift.org/migration/documentation/swift-6-concurrency-migration-guide/)
for the selected toolchain.

Adapted from the [reviewed upstream skill](https://github.com/emilkowalski/skills/blob/3ee2f065beba5b627beba0217d79d17b9c2a8423/skills/write-swift/SKILL.md) under the
[upstream license](LICENSE.upstream.txt). This edition adds a local
worked example, failure cases and an independent verification procedure.
