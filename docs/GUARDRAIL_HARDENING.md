# Guardrail Safety Changes (Unreleased)

These are source changes, not published fixes. Existing installed packages,
container images, and Open WebUI filter copies are unchanged. New source versions
are prepared below, but no release tags have been created or moved.

| Component | Prepared version (not published) |
| --- | --- |
| strands-deepkeep | 0.1.2 |
| agno-deepkeep | 0.1.3 |
| crewai-tools-deepkeep | 0.1.4 |
| pydantic-ai-deepkeep | 0.1.2 |
| Agentgateway image / app | 0.1.1 |
| Open WebUI filter | 0.1.2 |

On 2026-12-28, the four prepared Python versions were absent from their existing
PyPI projects. Recheck availability immediately before any approved publication.
Agentgateway still requires its unused-version registry preflight.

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

After review and release approval:

1. Recheck that the prepared versions remain unused.
2. Review the Open WebUI listing update described below.
3. Run tests/build checks, create new monorepo tags, and use the existing gated
   independent release paths. Do not move historical tags or reuse published
   versions.
4. Update the Open WebUI marketplace's embedded filter, not just its repository
   link. Users with installed copies must upgrade.
5. Update any external pinned versions or copied examples that require changes;
   catalogs already linking to the monorepo need no repository-link PR.

Publishing remains disabled. The user explicitly selected PR preparation only
on 2026-12-28. No registry writes or marketplace edits are part of these source
changes.

### Open WebUI Listing Preparation

After release approval, replace the listing's complete embedded filter with
`integrations/openwebui/deepkeep_openwebui_filter.py`, whose header is prepared
as 0.1.2. Verify the saved listing code exactly matches the approved source.
Keep its Repository link on the monorepo. Do not relabel the historical
standalone v0.1.1 release as containing these fixes; retain it as historical
until an approved new release URL exists. This PR does not edit the live listing.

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
versions and rebuild before any approved publication. Prepared versions were
subsequently assigned as listed above; new validation is required on the PR.

The tests use synthetic data and mocked moderation responses. They do not prove
deployed framework/streaming behavior, live DeepKeep enforcement, or licensed
Kong gateway enforcement.

Revalidated on 2026-12-28 with the prepared source versions: the same 616 tests
passed, and all eight newly built wheel/source artifacts passed `twine check`.
