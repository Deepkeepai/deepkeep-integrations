# Guardrail Safety Changes — Released 2026-12-28

These fixes were published after explicit approval. Existing installed packages,
container images, and Open WebUI filter copies require upgrades; they are not
updated automatically. See [release evidence](RELEASES.md#security-releases--2026-12-28).

| Component | Published version |
| --- | --- |
| strands-deepkeep | 0.1.2 |
| agno-deepkeep | 0.1.3 |
| crewai-tools-deepkeep | 0.1.4 |
| pydantic-ai-deepkeep | 0.1.2 |
| Agentgateway image / app | 0.1.1 |
| Open WebUI filter | 0.1.2 |

The four Python releases are on their existing PyPI projects. Agentgateway 0.1.1
and `latest` were published after unused-version preflight. Open WebUI 0.1.2 is
available as a GitHub release asset and in the existing marketplace listing.

## Decision Handling

Agno, CrewAI, Pydantic AI, Open WebUI, Agentgateway, and Strands now block malformed
moderation decisions and redact/modify decisions without valid replacement text.
An empty replacement string is valid and remains empty.

The supported no-action response is an object with a `verbosity` list, which can
be empty; an explicit `allow` action is not required. Entries must have object
`details`. Replacement text must come from `details.modified` on a redact/modify
entry. Echoed `inputs` content is not accepted as a sanitized replacement.
If any modifying policy lacks a valid replacement, another policy's replacement
cannot make that decision safe.

Transport-error fail-open settings remain explicit opt-ins where supported.
They do not override an explicit block or an incomplete replacement decision.

## Replacement Scope

- **Strands:** replace the complete selected message content, rather than only
  its first text block. Original text and tool-use blocks are not retained.
  Input replacement deep-copies the messages to avoid mutating the source list.
- **Pydantic AI:** preserve empty replacements. Block replacement when the
  evaluated scope is not exactly one string-valued part, including multi-part,
  multi-message, list-valued, and mixed text/tool-call content.
- **Agentgateway:** mask only a single message or choice. Reject ambiguous
  multi-message input replacement and clear all choices for ambiguous output
  replacement. Ordinary no-action decisions still permit multi-message content.
- **CrewAI hooks:** block aggregate input replacement across multiple messages
  rather than rewriting only the last message.
- **Agno task inputs/outputs, CrewAI task outputs, and Open WebUI's selected
  message:** replace the evaluated content value, including an empty string.

These conservative restrictions can cause more requests to block. They avoid
inventing a mapping from one aggregate replacement to multiple original objects.
They do not certify streaming enforcement or licensed Kong runtime behavior.

## Release Follow-Up

Publication and artifact verification are complete. All six new annotated tags
point to approved commit `5d24cb848ae05cf1da59a276f7a797aec7b3c973`; historical
tags were not moved. The publishing gate is restored to `false`.

1. Upgrade installed packages, deployed images, and copied filter functions.
2. The existing Open WebUI marketplace code and Release URL have been updated
   and publicly verified; users must still upgrade installed copies.
3. Update external pinned versions or copied examples as needed; catalogs already
   linking to the monorepo need no repository-link PR.

### Open WebUI Listing Preparation

Replace the listing's complete embedded filter with the published 0.1.2
[release asset](https://github.com/Deepkeepai/deepkeep-integrations/releases/download/openwebui/v0.1.2/deepkeep_openwebui_filter.py).
Verify the saved code matches tagged source. Keep its Repository link on the
monorepo and set its Release URL to the new monorepo 0.1.2 release. Retain the
standalone v0.1.1 release as history, not as containing these fixes. After the
initial sign-in handoff timed out, the original publisher signed in and the
listing was updated at `2026-12-28T08:45:46Z`. Public API verification confirmed
the complete saved code and both URLs. See
[details](../integrations/openwebui/COMMUNITY_LISTING.md).

## Local Validation

Python 3.12 validation on 2026-12-16:

| Suite | Passed |
| --- | ---: |
| Agentgateway | 44 |
| Agno | 35 |
| CrewAI | 30 |
| Open WebUI | 36 |
| Pydantic AI | 42 |
| Strands | 21 |
| Kong LuaJIT regression suite (unchanged) | 382 |
| Root release-tooling unit tests (unchanged) | 26 |
| Total | 616 |

All four Python packages built as wheels and source distributions; all eight
artifacts passed `twine check`. Those December 16 artifacts retained
the old version numbers, **not release candidates to upload**. Assign new unused
versions and rebuild before any approved publication. New versions were
subsequently assigned as listed above and validated before publication.

The tests use synthetic data and mocked moderation responses. They do not prove
deployed framework/streaming behavior, live DeepKeep enforcement, or licensed
Kong gateway enforcement.

Revalidated on 2026-12-28 with the prepared source versions: the same 616 tests
passed, and all eight newly built wheel/source artifacts passed `twine check`.

After publication, all eight downloaded Python artifacts matched their recorded
hashes and approved own-module source; all eight publish attestations verified.
Fresh installed-wheel tests passed 128 tests without skips. Agentgateway passed
an independent immutable pull/startup/health check. The Open WebUI downloaded
asset matched tagged source. These checks retain the live/runtime limits above.
