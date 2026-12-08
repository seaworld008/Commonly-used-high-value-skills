---
name: design-mobile-apps
description: Design or revise mobile app screens with Sleek and translate approved designs into React Native or HTML.
zh_description: "使用 Sleek 设计或迭代移动端界面，并落地为 React Native 或 HTML。"
version: "1.0.0"
author: "Sleek"
source: "github:designed-by-ai/skills"
source_url: "https://github.com/designed-by-ai/skills/blob/f47b51b1bccec1eb6394709edd0230db0c32863f/skills/design-mobile-apps/SKILL.md"
license: "MIT"
tags: ["mobile", "design", "sleek"]
created_at: "2026-12-08"
updated_at: "2026-12-08"
quality: 2
complexity: "intermediate"
---

# Design Mobile Apps with Sleek

## When to use

Use when the user chooses Sleek or wants to implement an approved Sleek design.
Establish the app's audience, target platform, required screens and design constraints
before sending the brief.

## Workflow

1. Read the project's existing components and screen states. Identify reusable
   typography, layout and interaction patterns and capture the required empty, loading,
   error and success states.

2. If Sleek is available and authorized for this task, check the current API
   specification and use the existing private `SLEEK_API_KEY`. Use the documented login
   process when the key is absent and access is required.

3. Use the intended project and screen IDs. Store IDs by response field and verify the
   project before updating an existing asset. Keep the brief limited to material
   approved for the design service.

4. Check HTTP status and the documented response envelope. If generation runs
   asynchronously, inspect its final outcome before fetching design outputs. Avoid
   restarting a request with an unknown write outcome.

5. Implement the approved design using existing components where practical. Compare
   hierarchy, layout and interaction at the intended device size and verify
   accessibility and responsive behaviors.

## Choose the path

| Situation | Action |
| --- | --- |
| Create | Use the smallest brief that specifies the task and screen state. |
| Revise | Target the existing screen and state what should change. |
| Implement | Inspect approved output and adapt it to the authorized framework. |

## Example

For checkout, specify the address, delivery option, review and payment error screens
with fake order data. Evaluate the spacing and flow before creating downstream code.

```bash
curl --fail --silent --show-error https://sleek.design/api/v1/spec.json -o sleek-openapi.json
```

## Verify the result

- Verify mobile keyboard, safe area and touch behavior where applicable.
- Record project and screen IDs or design links without exposing credentials.
- If remote design generation is unavailable, preserve the brief and work from an
  authorized local design.

## References

- [Reviewed upstream](https://github.com/designed-by-ai/skills/blob/f47b51b1bccec1eb6394709edd0230db0c32863f/skills/design-mobile-apps/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Sleek API specification](https://sleek.design/api/v1/spec.json)
