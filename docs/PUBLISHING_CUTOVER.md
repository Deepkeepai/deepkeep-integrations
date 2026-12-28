# Publishing Cutover

Initial audit: 2026-11-05. All four Python metadata releases were published and
verified on 2026-11-08; Agentgateway image 0.1.0 followed on 2026-11-09. See
[RELEASES.md](RELEASES.md). No npm package has been published here. Agno's old
publisher is disabled; Agentgateway's old CI was changed to build/test without
image pushes before archival. Five legacy repositories were archived in the
original approved batch, and Agentgateway was subsequently archived separately;
see [LEGACY_RETIREMENT.md](LEGACY_RETIREMENT.md). Strands was also subsequently
archived after its catalog update merged and deployed.

Security patches for all four Python packages, Agentgateway 0.1.1, and the
Open WebUI 0.1.2 GitHub release asset were published and verified on 2026-12-28.
See [release evidence](RELEASES.md#security-releases--2026-12-28). The marketplace
listing was subsequently updated and publicly verified. Existing installations require
upgrades; the global publishing gate is restored to `false`.

## Verified State

- `MONOREPO_PUBLISHING_ENABLED` is explicitly `false`.
- Imported source revisions and ancestry are recorded in `MIGRATION.md`; the
  monorepo packages include subsequent metadata, documentation, and version edits.
- Five in-scope job environments retain reviewer `gilarel` and allow
  deployments only from branch `main`: `release-agentgateway`,
  `release-strands`, `release-agno`, `release-crewai`, `release-pydantic-ai`.
- Six publishing environments were originally configured. After n8n exclusion
  merged, unused `release-n8n` was removed after rechecking zero secrets,
  variables, and deployments. The five in-scope publishers and unrelated
  environments remain; no standalone environment or npm settings were changed.
- Self-review is allowed, so the author can explicitly approve a manually
  dispatched release. This is an approval gate, not two-person separation of duty.
  Repository administrators can change protection settings; do not treat names
  or reviewer configuration as immutable security boundaries.
- No repository Actions secrets were copied. PyPI publication uses OIDC;
  Agentgateway uses GitHub's automatically supplied `GITHUB_TOKEN`.
- All four PyPI runs succeeded after environment approval. The last three reviews
  were submitted through the CLI at the owner's explicit request, not browser
  clicks. Their artifacts and installed-wheel tests verified. Successful CI by
  itself is not proof of registry publishing authorization.
- The December 28 security releases also passed all five publishing workflows.
  Owner-authorized CLI approvals, eight verified Python artifacts/attestations,
  128 installed-wheel tests, independent image verification, and the matching
  Open WebUI release asset are recorded in the release ledger.

## Registry Bindings To Configure

These are required settings. All four PyPI paths have been demonstrated by
successful attested publications. Agentgateway's GHCR publishing and read-only
image verification succeeded. The root pipeline covers these five publishable
distributions only. n8n is permanently standalone at
https://github.com/Deepkeepai/n8n-nodes-deepkeep, with CI and Release still active.
No npm registry-trust migration is known and no monorepo npm release occurred.
Do not configure monorepo npm trust or stop the standalone n8n publisher.
If a monorepo npm trusted-publisher entry was manually added outside this work,
its npm project owner should remove that entry while preserving the standalone
publisher. Private npm bindings were not inspected or edited here.
Use existing PyPI projects, not differently named replacement packages.

| Field | Value |
| --- | --- |
| Provider | GitHub Actions |
| Owner / organization | `Deepkeepai` |
| Repository | `deepkeep-integrations` |
| Workflow filename | `release.yml` |
| Workflow path, for reference | `.github/workflows/release.yml` |

The registry form takes the filename, not the display name `Release Integration`.
Select the exact package-specific environment:

| Registry | Existing package | Environment | Recorded published version |
| --- | --- | --- | --- |
| PyPI | `strands-deepkeep` | `release-strands` | `0.1.2`, verified publication |
| PyPI | `agno-deepkeep` | `release-agno` | `0.1.3`, verified publication |
| PyPI | `crewai-tools-deepkeep` | `release-crewai` | `0.1.4`, verified publication |
| PyPI | `pydantic-ai-deepkeep` | `release-pydantic-ai` | `0.1.2`, verified publication |

For PyPI, use each existing project's **Publishing** settings and add a GitHub
trusted publisher with the fields above. Keep the environment restriction rather
than granting an unrestricted workflow identity. Do not introduce a shared
`PYPI_API_TOKEN` to bypass trust configuration.

Reference: [PyPI publisher setup](https://docs.pypi.org/trusted-publishers/adding-a-publisher/).

During the 2026-11-05 audit, the local `npm whoami` check returned HTTP 401.
This historical observation means no usable local npm
session was available; it does **not** prove that GitHub OIDC publishing would
fail. Registry settings require the appropriate project-owner account and have
not been inspected through an authenticated registry management session.

## Agentgateway Container Access

Keep `ghcr.io/deepkeepai/agentgateway-deepkeep-webhook` unchanged. Its publishing
job uses environment `release-agentgateway` and `GITHUB_TOKEN` with `packages: write`.

In the existing container package's GitHub settings, verify the new repository
has Actions write access. Repository admin access alone does not prove access to
an existing package. Changing source repositories does not transfer package access.

Settings: https://github.com/orgs/Deepkeepai/packages/container/agentgateway-deepkeep-webhook/settings
Under **Manage Actions access**, add `Deepkeepai/deepkeep-integrations` with
**Write** permission. Do not change visibility, inheritance, or the linked source
repository as a side effect. This ACL has no documented public REST write endpoint;
the package administrator must use the authenticated settings page.

The container workflow now performs read-only registry preflight: it requires
the selected version to be absent and captures the existing `latest` digest.
After pushing, it requires both tags to match the build digest. These checks use
the job token without printing credentials and fail closed on unexpected registry
responses. They do not grant the repository access or prove write permission
before a successful push. If postflight fails, inspect the registry before any
retry; do not overwrite a version that may already have been published.

The current CLI token lacks `read:packages`; the package API returned HTTP 403.
Package association, inherited permissions, and visibility were not inspected
or explicitly changed. No personal token scopes were expanded. The package owner
granted the monorepo Actions access; job-scoped tokens successfully published,
read back, and pulled images 0.1.0 and 0.1.1. Their release/previous digests and isolated
runtime-health check are recorded in [RELEASES.md](RELEASES.md). This verifies the
workflow access path without requiring package-admin rights for the CLI account.

## Coordinate Existing Publishers

| Integration | Existing publication path | Cutover requirement |
| --- | --- | --- |
| n8n (excluded) | Standalone CI and Release remain active; `release.yml` uses `v*.*.*` tag pushes and npm OIDC/provenance | No cutover: retain standalone publishing and repository settings |
| Agentgateway | Legacy publisher was disabled before cutover; legacy repository is now archived | Monorepo image 0.1.0 verified before archival; authenticated post-archive digest, pull, and health checks passed as recorded in the retirement record |
| Agno | Old publisher was disabled before cutover; legacy repo is now archived | Historical test results are retained; active validation belongs in the monorepo. Token revocation is separate owner cleanup |
| Strands | No repository-defined old publisher found | Monorepo 0.1.2 verified; keep old manual upload paths idle |
| CrewAI | No repository-defined old publisher found | Monorepo 0.1.4 verified; keep old manual upload paths idle |
| Pydantic AI | No repository-defined old publisher found | Monorepo 0.1.2 verified; keep old manual upload paths idle |

Absence of a checked-in workflow does not prove there is no publisher. Original
repositories were authoritative before the approved cutovers. The four Python
projects and Agentgateway now have verified monorepo publication paths. Do not
disable unrelated workflows or archive repositories as a side effect.

## Prepare Fresh Versions

Historically, the imported npm/PyPI package versions matched already published versions.
The [four Python metadata patches](PYTHON_RELEASE_CANDIDATES.md) have now been
published and cannot be reused. For any future release, prepare another reviewed,
unused version bump and rerun tests/build/artifact checks before creating its tag.
Do not use republishing as a permission test. n8n is permanently excluded.

The release validator checks tag/package agreement and monorepo layout, not
whether that version is still unused in a registry. Recheck registry availability
immediately before release. Tags are immutable release references; do not move
an imported historical tag or reuse an existing package version.

For Agentgateway, select a new immutable image version and verify it is unused.
The release also moves `latest`, so obtain explicit rollout approval first.

## Execute Only After Approval

1. Confirm the selected integration's source snapshot, package ownership, new
   version, tests, and exact new trust binding or GHCR permission.
2. Coordinate the old publishing path and confirm it cannot publish concurrently.
3. Confirm the protected environment reviewer and `main` branch policy still exist.
4. Merge the reviewed version bump to `main`; create and push the new tag
   `<integration>/vMAJOR.MINOR.PATCH` at that monorepo commit.
5. Only after explicit release approval, enable `MONOREPO_PUBLISHING_ENABLED`,
   dispatch `Release Integration` on branch `main` with the selected integration
   and exact tag, then review the waiting environment deployment.
6. Verify package contents, registry metadata, installation, provenance where
   available, and container digest. Restore `MONOREPO_PUBLISHING_ENABLED=false`
   outside the explicitly approved release window, including on failure.
7. Recheck upstream documentation and catalog destinations after acceptance.
   Keep old repositories/raw files accessible during compatibility validation.

Do not create GitHub Releases against imported historical source tags. Historical
Agno tags contain original publishers outside the new workflow's gate. See
[MIGRATION.md](../MIGRATION.md) for the history-preservation warning.

## Strands Catalog Provenance Warning

[Strands PR #5852](https://github.com/strands-agents/harness-sdk/pull/5852)
originally reported a mismatch between PyPI's old repository metadata and the
proposed catalog link. The verified 0.1.1 release now advertises the monorepo and
has cryptographically verified publish attestations. The PR description links
to that evidence; the human author supplied the overview and confirmed review.
The provenance warning is historical: the PR merged 2026-12-07, its live links were verified 2026-12-11,
and the standalone source repository was subsequently archived.

Published metadata cannot be changed by editing a repository README or PR body.
It must be corrected through a new package release after the publisher cutover.
