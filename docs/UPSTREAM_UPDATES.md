# Upstream Link Updates

## Current Status (2026-12-28)

This summary supersedes the historical submission notes below.

| Item | Current state |
| --- | --- |
| Agentgateway | Website PR #1475 merged; all four live guides verified. Legacy repository subsequently archived; authenticated post-archive image pull/health check passed. |
| Strands | Catalog PR #5852 merged 2026-12-07; live monorepo repository/guide links verified 2026-12-11. Standalone repository archived with approval. |
| Open WebUI | Filter 0.1.2 is published as a GitHub release asset and in the existing marketplace listing. After publisher sign-in, saved code and Repository/Release URLs were publicly verified; updated 2026-12-28 08:45:46 UTC. |
| n8n | Permanently standalone. User reported sending the standalone catalog correction; no duplicate was sent here. Live catalog verification remains pending. |
| Agno overview | PR #760 remains open; [review follow-up](https://github.com/agno-agi/docs/pull/760#issuecomment-8141981423) posted. |
| Portkey | PR #1701 remains open; [review follow-up](https://github.com/Portkey-AI/gateway/pull/1701#issuecomment-8141981954) posted. Historical local validation was not represented as a fresh run. |
| Dify | 0.1.16 PR #2900 is merged. Its package identifies `Deepkeepai/dify-plugins`, not this monorepo, as source. A [classification follow-up](https://github.com/langgenius/dify-plugins/pull/2900#issuecomment-8141982458) was posted; no maintainer answer is claimed. Keep the fork active. |
| Mozilla any-guardrail | PR #265 remains a draft; [scope follow-up](https://github.com/mozilla-ai/any-guardrail/issues/264#issuecomment-8141983062) posted. Scope agreement, contract/live verification, and full validation are still prerequisites. |
| Pipedream | PR #21735 contains fix commit `3d4abe2e84435295303671071d6495187deb3e46`; 72 local tests and targeted lint passed. No publication is claimed. |

After initially selecting PR preparation only, the user explicitly approved
merging and publishing the security fixes. The four Python releases, Agentgateway
0.1.1, and Open WebUI 0.1.2 release asset are published and verified; see
[release evidence](RELEASES.md#security-releases--2026-12-28) and
[behavior changes](GUARDRAIL_HARDENING.md). The gate is restored to `false`.
Existing installations require upgrades. The Open WebUI marketplace update is
complete; see [verification details](../integrations/openwebui/COMMUNITY_LISTING.md).

## Historical Submission Notes

The GitHub submissions below were opened on 2026-11-05. Agentgateway subsequently
merged, and all four published guide versions were verified with the new source
link; Strands is still awaiting review. Replacement directory URLs returned
HTTP 200 before submission. Source repositories remain available. The four Python
metadata releases and Agentgateway image 0.1.0 are now verified. Agno's old
publisher is disabled, and Agentgateway's legacy CI builds/tests without pushing.
See [REFERENCE_AUDIT.md](REFERENCE_AUDIT.md) for acceptance evidence and caveats.

| Update | Submission | Status / next action |
| --- | --- | --- |
| Agentgateway | [website #1475](https://github.com/agentgateway/website/pull/1475) | Merged 2026-11-09; all four live guides verified with the new link and unchanged image name |
| Strands | [harness-sdk #5852](https://github.com/strands-agents/harness-sdk/pull/5852) | Ready for maintainer review; user-authored overview and link review completed |
| Open WebUI | [Existing listing](https://openwebui.com/posts/11544def-a732-4f5a-bb04-8df2e9fedd7e) | Repository URL updated by publisher and publicly verified; retain historical v0.1.1 release URL |
| n8n | Earlier email request sent, user-reported; monorepo destination superseded | Canonical source is the standalone repository; no counterrequest sent, catalog follow-up/live verification pending |

The remaining specifications and request text are retained for review and follow-up.
All seven non-n8n legacy source notices are live, including the merged Open WebUI
and Kong README-only PRs. They are tracked in
[MIGRATION.md](../MIGRATION.md#legacy-repository-notices); they are distinct from
official framework documentation submissions.

## Agentgateway Website

Repository: `agentgateway/website`; base branch: `main`.

Suggested title: `docs: point DeepKeep adapter links to integrations monorepo`

In each of these files, replace only
`https://github.com/Deepkeepai/agentgateway-deepkeep-webhook` with
`https://github.com/Deepkeepai/deepkeep-integrations/tree/main/integrations/agentgateway`:

```text
content/docs/standalone/latest/integrations/llm/guardrails/deepkeep.md
content/docs/standalone/main/integrations/llm/guardrails/deepkeep.md
content/docs/standalone/1.6.x/integrations/llm/guardrails/deepkeep.md
content/docs/standalone/1.5.x/integrations/llm/guardrails/deepkeep.md
```

Recheck for newly added versions at submission time. Preserve internal guide
navigation and `ghcr.io/deepkeepai/agentgateway-deepkeep-webhook:latest`.

Suggested PR body:

```text
DeepKeep's webhook adapter source is now also available in its public integrations
monorepo. Update the repository links across the existing versioned guides to the
adapter's exact directory. The image name, webhook routes, configuration, and
examples are unchanged. The original repository remains accessible during the
migration.

Validation: the replacement directory and README are publicly accessible.
No runtime or container configuration changes are included.
```

Only include the validation statement after performing that check. After merge,
verify all affected rendered guide versions.

## Strands Catalog

Repository: `strands-agents/harness-sdk`; base branch: `main`.
File: `site/src/content/catalog/strands-deepkeep.yaml`.

Suggested title: `docs: update DeepKeep catalog repository and guide links`

Strands requires a Human Overview written by the human author, not an AI agent.
The user supplied "The reason is housekeeping.", confirmed review of the two
URL changes, and explicitly authorized marking the PR ready. Those two human
checklist items are now checked; the unrun `hatch run prepare` item is not.
Its description documents the original metadata mismatch and now links to the
verified Strands 0.1.1 release, whose published URLs and attestations identify the
monorepo. The old bot comment may remain until upstream rechecks; maintainer
acceptance and deployment verification are still pending.

Replace the existing two fields without adding a second catalog record:

```yaml
github: https://github.com/Deepkeepai/deepkeep-integrations/tree/main/integrations/strands
docsUrl: https://github.com/Deepkeepai/deepkeep-integrations/tree/main/integrations/strands#readme
```

Keep the `strands-deepkeep` package field, partner classification, dates, and
other metadata unchanged. Do not edit generated popularity statistics.

Suggested PR body:

```text
Update the existing DeepKeep partner integration's source and documentation links
to its directory in DeepKeep's public integrations monorepo. The PyPI package
name, Python imports, and integration behavior are unchanged. The original
repository remains accessible during migration.

Validation: the integration directory and README are publicly accessible.
```

After merge, verify both links on https://strandsagents.com/integrations/.

## n8n Catalog Request

Use the existing Creator Portal record or contact catalog maintainers; the
specific public catalog record was not found in `n8n-io/n8n-docs`.
On 2026-11-05 the portal redirected to a sign-in page. GitHub authentication does
not provide access to this separate account, and no catalog change was submitted.

The user subsequently accessed the portal, reported that only the name could be
edited, and sent a monorepo repository-URL request by email. That earlier request
is now superseded: n8n requested exclusion from the monorepo and the user set a
permanent standalone boundary. The canonical current desired source URL is
https://github.com/Deepkeepai/n8n-nodes-deepkeep. Receipt or acceptance of the old
email is unverified; the last recorded public catalog link was the organization.
No counterrequest or duplicate request was sent here. Follow-up and live
verification remain pending. The following is desired request text, not a sent request:

```text
Please update DeepKeep's GitHub resource link on
https://n8n.io/integrations/deepkeep/ to:
https://github.com/Deepkeepai/n8n-nodes-deepkeep

The verified npm package remains n8n-nodes-deepkeep. Its package name and node
identity are not changing. Please also review the operation descriptions against
the current package, since the page currently describes legacy Firewall
Conversation operations.
```

The public standalone repository remains active with CI and Release unchanged;
there is no monorepo npm release or known npm registry-trust migration. Do not
configure monorepo npm publishing or create a duplicate verified-node record.

## Other Integrations

- Open WebUI: [the live listing](https://openwebui.com/posts/11544def-a732-4f5a-bb04-8df2e9fedd7e)
  now points to the monorepo directory. The saved edit was verified through its
  official API. The existing listing now contains the published 0.1.2 filter and
  new Release URL; its complete code and links were publicly verified.
  [Details](../integrations/openwebui/COMMUNITY_LISTING.md) are recorded.
- Agno: retain the official cookbook source link. No stale vendor repository link
  was found in the live example, so there is no mandatory replacement PR.
- CrewAI: maintain vendor-hosted instructions as requested by maintainers; no
  accepted DeepKeep page exists to update.
- Kong: published schemas confirm `block_detail` for 3.14-3.16. The current
  examples fail closed rather than claim unsupported masking. A new proposal
  still needs licensed gateway HTTP/template enforcement tests.
- Pydantic AI: a renewed listing proposal requires maintainer consultation and
  community-adoption work, not a mechanical URL replacement.
