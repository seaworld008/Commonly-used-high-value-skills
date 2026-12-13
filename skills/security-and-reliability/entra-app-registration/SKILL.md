---
name: entra-app-registration
description: 'Set up Microsoft Entra app registrations. Use when sign-in, redirect URIs, audience, consent or delegated versus application permissions need diagnosis.'
zh_description: "配置 Microsoft Entra 应用注册、OAuth 流程、重定向 URI、同意与最小权限。"
version: "1.0.1"
author: "Microsoft"
source: "github:microsoft/azure-skills"
source_url: "https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/entra-app-registration/SKILL.md"
license: "MIT"
tags: ["entra", "oauth", "identity"]
created_at: "2026-12-08"
updated_at: "2026-12-13"
quality: 2
complexity: "intermediate"
---

# Entra App Registration

## When to use

Use for an application identity or MSAL integration. Identify the intended tenant,
audience, client type and API before proposing permissions.

## Workflow

1. Choose single-tenant or multi-tenant deliberately. Identify the app registration and
   tenant service principal separately, and confirm which identity runs the target code.

2. Map web server, SPA, native app and headless process to the supported login flow.
   Specify exact redirect URIs for each environment and keep redirect changes narrow.

3. Choose delegated permissions for user-context calls or application permissions for a
   workload where appropriate. Document the Graph or custom API resource, exact
   scope/role and consent path.

4. Use a managed identity or workload federation when supported for non-interactive
   access. If a credential is necessary, set an expiry and store it in the approved
   secret store.

5. Test sign-in and one minimal API call with a staging tenant or fixture. Validate
   issuer, audience and granted permissions without logging tokens.

## Choose the path

| Situation | Action |
| --- | --- |
| SPA or native app | Use a public-client flow and PKCE where supported. |
| Web server | Retain confidential-client credentials server-side. |
| Daemon | Use an application identity and the minimum app roles. |

## Example

For a single-tenant web application, register a staging callback matching the HTTPS
route and a separate local-development callback. Diagnose a redirect error by comparing
the URI in the request and the registered entry exactly.

```text
Application: demo portal, single tenant
Platform: confidential web client
Callback: https://staging.example.invalid/auth/callback
API access: one delegated scope required by the staging route
Test: sign in and call the approved read operation
```

## Trace a sign-in failure without capturing tokens

Identify the calling application, tenant, platform, target API and
callback path using non-secret identifiers. Walk the flow in order
and record where it first diverges from a working configuration.

| Last successful stage | Inspect next |
| --- | --- |
| Browser reaches the authorization page | Compare the actual callback URI with the platform registration, including scheme and path. |
| Callback arrives | Inspect the application correlation result and intended client configuration. |
| Token acquisition succeeds | Compare the intended resource audience and required permission type with the API contract. |
| One tenant succeeds | Compare tenant-specific consent and assignment without assuming wider access. |

Use a test principal with the narrowest existing grant. Never paste
authorization codes or token bodies into tickets. Keep requested API
permissions separate from grants that actually exist and distinguish
a proposed registration change from an authorized consent operation.

## Verify the result

- Record tenant, client ID, audience, permissions and consent state without secret
  values.
- Check user sign-in and permission failures separately.
- Verify accidental broad roles and production redirect changes are excluded from the
  result.

## References

- [Reviewed upstream](https://github.com/microsoft/azure-skills/blob/2863dac2d3dfe067dfa7cee58fc202dc2044fe16/skills/entra-app-registration/SKILL.md) and [distribution license](LICENSE.upstream.txt).
- [Microsoft identity platform app registration](https://learn.microsoft.com/entra/identity-platform/quickstart-register-app)
