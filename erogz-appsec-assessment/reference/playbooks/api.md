# Playbook: API

Checks for REST, GraphQL, gRPC and webhook endpoints. Map findings to API
Security Top 10:2023 and ASVS V4 and V8.

## Object level authorization (API1)

- Swap numeric, UUID and slug IDs between two tester accounts and tenants.
- Nested resources, bulk endpoints, export endpoints, file downloads.
- Enumeration patterns and predictable identifiers.
- Evidence: response from account A containing data owned by account B.

## Authentication (API2)

- Token lifetime, revocation, rotation.
- JWT: signature, `alg` handling (none, algorithm confusion), exp, nbf, aud,
  iss, kid injection.
- API keys: scope, rotation, exposure in URLs or logs.
- OAuth: redirect URI exact match, PKCE, state, implicit flows, scope upgrade.
- Password reset and magic link tokens: entropy, single use, expiry.
- Credential stuffing and lockout behavior.

## Object property level (API3)

- Every field returned per role: hidden, internal and other tenant fields.
- Mass assignment: send fields the UI hid (role, owner, price, verified).
- Field filtering, GraphQL field access, nested object expansion.
- Evidence: response body showing an extra field, or stored state changed.

## Resource consumption (API4)

- Pagination caps, payload size, file size, query complexity, timeout.
- Rate limits on expensive and auth endpoints.
- GraphQL: depth, aliasing, batching, introspection impact.
- Evidence: a request accepted past the documented limit.

## Function level authorization (API5)

- HTTP method changes on the same route (GET to DELETE, POST to PUT).
- Admin and internal paths with a normal token.
- Hidden actions, debug endpoints, `_internal` routes.
- Role checks on batch and job handlers.
- Evidence: successful response with a forbidden role.

## Sensitive business flows (API6)

- Coupon reuse, mass booking, review spam, invite abuse, refund loops.
- Velocity checks and bot controls.
- Step order and replay of completed steps.

## SSRF (API7)

- URL parameters: webhooks, previews, imports, PDF generators, image fetchers.
- Internal ranges, cloud metadata endpoints, redirects, DNS rebinding.
- Evidence: server response or timing proving a fetch to an internal target,
  done only at Tier 3 and only against the agreed scope.

## Misconfiguration (API8)

- CORS: origin reflection, wildcard with credentials.
- Verbose errors, debug headers, Swagger or docs exposed in production.
- Default endpoints, missing headers, TLS.

## Inventory (API9)

- Old API versions, staging hosts, shadow endpoints, docs drift.
- Compare OpenAPI or GraphQL schema against live routes in scope.

## Third party consumption (API10)

- Webhook signature validation.
- Upstream payload validation, redirect policy, timeouts.
- Unsafe deserialization of third party responses.
- Evidence: an unsigned webhook accepted, a redirect followed to an internal
  host.

## GraphQL specific

- Introspection exposure, query depth, field suggestion leakage.
- Batching and aliasing, resolver level authorization per field.
- Evidence: one request that returns fields or objects the role cannot see.
