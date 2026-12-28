# Open WebUI Community Listing Update

Verified listing: https://openwebui.com/posts/11544def-a732-4f5a-bb04-8df2e9fedd7e

Edit page: https://openwebui.com/posts/11544def-a732-4f5a-bb04-8df2e9fedd7e/edit

The listing is published under `@gilharel11159626bf`. The publisher updated its
Repository URL to the monorepo directory; the official public API confirms the
saved update at 2026-11-09 08:43:47 UTC. Version 0.1.2 was published on 2026-12-28 as
a [GitHub release](https://github.com/Deepkeepai/deepkeep-integrations/releases/tag/openwebui/v0.1.2).
The original v0.1.1 release remains valid as history, but does not contain these
fixes. The first listing edit attempt required sign-in and the handoff timed out.
The original publisher subsequently signed in; the existing listing was updated
at **2026-12-28 08:45:46 UTC**. An unauthenticated read of the
[official public API](https://api.openwebui.com/api/v1/posts/11544def-a732-4f5a-bb04-8df2e9fedd7e)
verified the saved 9,802-byte filter exactly matches tagged 0.1.2 source, SHA-256
`60b20358b7a4fb7dc5a9e444651b3a8f1a58b7e5d439ef6c43d03972372d67e0`.
The monorepo Repository URL and new 0.1.2 Release URL were also verified.
No duplicate listing was created. Installed function copies still require upgrades.

## If The Edit Link Returns Home

The site's root is now a marketing page; its verified Community link points to
https://openwebui.com/home. Sign in directly at
https://openwebui.com/auth?type=login using the original community-account login
method. The current page offers email/password, Google, and GitHub. The
[official community documentation](https://docs.openwebui.com/ecosystem/community/)
confirms this account is separate from a self-hosted Open WebUI account.

After signing in, use the Community page's Profile navigation to check that the
account is `@gilharel11159626bf`, then retry the edit link above. Authenticated
editor controls may change, so do not assume a particular tab or form label.
Do not create a duplicate account/listing to work around an edit issue.

If the correct publisher account still redirects home, ask through the
[official Discord](https://discord.gg/5rJgQTnV4s) for the supported editor or
website-bug reporting route. A dedicated website issue tracker/channel was not
verified. Include the public post ID and redirect behavior, but no credentials.

## Completed 0.1.2 Security Update

The following update was completed and publicly verified after private sign-in
as the original publisher; retain this checklist for reference:

1. Edit this existing listing; do not create a duplicate.
2. Replace its complete embedded code with the
   [published filter asset](https://github.com/Deepkeepai/deepkeep-integrations/releases/download/openwebui/v0.1.2/deepkeep_openwebui_filter.py).
   Its header is 0.1.2; SHA-256 is
   `60b20358b7a4fb7dc5a9e444651b3a8f1a58b7e5d439ef6c43d03972372d67e0`.
3. Keep the Repository URL below. Set the Release URL to
   `https://github.com/Deepkeepai/deepkeep-integrations/releases/tag/openwebui/v0.1.2`.
   Do not relabel or remove the historical standalone v0.1.1 release.
4. Save and reload the public listing. Verify the saved code exactly matches the
   tagged source/release asset and check both saved URLs.
5. Tell users to update their installed function copies; listing publication
   alone does not update them. Keep valve values and API keys private.

The Raw Function URL is optional. The text below is available for description
updates; local mocked tests do not establish live deployment or streaming enforcement.

## Title

DeepKeep AI Firewall Filter

## Type

Function: Filter

## Short Description

Always-on Open WebUI filter for DeepKeep AI Firewall using v3 pre/post moderation endpoints.

## Description

DeepKeep AI Firewall Filter adds pre-model and post-model moderation to Open WebUI through a native Filter Function.

It checks user prompts before they reach the model and assistant responses before they are shown to users. Based on DeepKeep policy decisions, the filter can block, redact, modify, alert, or allow content.

The filter is designed for security and compliance use cases, so it is always-on when active and does not expose a user chat toggle.

## Features

- Pre-model prompt moderation with `/api/v3/openai/moderations/pre`.
- Post-model response moderation with `/api/v3/openai/moderations/post`.
- Supports DeepKeep actions: `block`, `redact`, `modify`, and `alert`.
- Admin-configurable Open WebUI Valves for API key, base URL, models, mode, timeout, fail behavior, and block message.
- Supports `pre`, `post`, and `both` modes.
- Supports `fail_closed` for mandatory enforcement and `fail_open` for availability-first deployments.
- Includes local tests and a direct DeepKeep v3 smoke-test script.

## Requirements

- Open WebUI with Function support.
- Python package: `httpx`.
- DeepKeep API key.
- DeepKeep v3 base URL.
- DeepKeep pre and/or post model/firewall identifiers.

## Configuration

Configure these valves after import:

- `DEEPKEEP_API_KEY`
- `DEEPKEEP_BASE_URL`
- `PRE_MODEL`
- `POST_MODEL`
- `MODE`
- `FAIL_MODE`
- `BLOCK_MESSAGE`
- `TIMEOUT`
- `priority`

## Recommended Usage

Enable the filter globally for mandatory firewall enforcement across Open WebUI models.

Use `MODE=both` and `FAIL_MODE=fail_closed` for strict pre/post moderation.

## Repository URL

https://github.com/Deepkeepai/deepkeep-integrations/tree/main/integrations/openwebui

## Raw Function URL

https://raw.githubusercontent.com/Deepkeepai/deepkeep-integrations/main/integrations/openwebui/deepkeep_openwebui_filter.py

## Tags

deepkeep, firewall, guardrails, moderation, pii, redaction, security, compliance, filter
