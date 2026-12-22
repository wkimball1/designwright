# STACK.md — Evidence- & Policy-Gated Stack Contract

Copy this template into a project and fill it from that project's own IT, security, and compliance evidence. The rows below are placeholders, not defaults: a status is never assumed.

## 1. Environment & Compliance Eligibility (Hard Gate)
Never recommend a `Blocked` stack as a primary choice. Use exactly one status per row: `Allowed`, `Conditional`, or `Blocked`. A runtime with no row is unknown, not allowed.

| Capability / Runtime | Status (`Allowed` / `Conditional` / `Blocked`) | Constraints (Auth, Creds, Network, Signing) | Notes |
| :--- | :--- | :--- | :--- |
| `<runtime, e.g. .NET / C#>` | `<status>` | `<constraint>` | `<evidence or approver>` |
| `<runtime, e.g. Python>` | `<status>` | `<constraint>` | `<evidence or approver>` |
| `<runtime, e.g. Node / Web UI>` | `<status>` | `<constraint>` | `<evidence or approver>` |
| `<runtime, e.g. Native Desktop Shell>` | `<status>` | `<constraint>` | `<evidence or approver>` |

## 2. Product Shape & Surface Mode
- Surface: `web-marketing` | `web-app` | `desktop-utility` | `native-desktop` | `cli-service`
- The surface is orthogonal to the `designwright-ui-loop` mode (Operate / Persuade / Read): the surface says where it runs, the mode says what the visitor is doing.
- Prototype lane: Throwaway/isolated spike allowed using synthetic fixtures (mock auth/data).
- Production lane: Must match `Allowed` runtimes and pass real auth/packaging checks.

## 3. Decoupled Architecture Split
- **Core / Engine (swappable):** `<runtime + language + streaming/parsing model>`
- **UI / Shell:** `<framework + token layer + accessibility primitives>`
- **Boundary Contract:** `<JSON/NDJSON schema, IPC, CLI exit codes, error/progress shape>`

## 4. Decision Log (Required)
- **Chosen:** `<stack>` — **Why it beat alternatives:** `<1-2 concrete reasons>`
- **Rejected:** `<alternative>` — **Disqualifier / trade-off:** `<policy or technical reason>`
