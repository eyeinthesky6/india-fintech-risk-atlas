> **Active Reference Specification:** Living contributor and agent workflow guide aligned with [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md). Enforces the single-work-unit PR rule, the Hard vs. Soft gates distinction, and local verification checks.

# Section-by-section agent workflow (v1)

**Goal:** one bounded research unit per PR. Never ask one agent to complete a product category in a single pass.

## Smallest work unit
One product + one topic/record, or at most five closely related records. Start with an inventory and stop after one unit. Stages: **discover → extract → draft → source-check → independent review → publish**. A draft may stop at any stage; it must be labeled accurately.

## Agent contract
1. Read `AGENTS.md`, `docs/RESEARCH_PROTOCOL.md`, `docs/DATA_MODEL.md`, `docs/CONTENT_SCHEMA.md`, and this document.
2. Identify the exact unit and scope, duplicate records, actor types and exclusions.
3. Search original RBI/NPCI/relevant regulator documents first; collect technical and operator references second. Record URL, exact passage, document version, applicability and retrieval date.
4. Write atomic claims with source locators in `research/evidence/<record-id>.md`. Do not claim verification from a search-result snippet.
5. Draft one record in the Ready-Reckoner 6-part layout; explain counterexamples, limitations and data access constraints.
6. Create `research/attestations/<record-id>.md` from the template. Check only steps actually completed. **Unchecked boxes are permitted for draft work**; do not falsely check a box to pass a gate.
7. Open the PR with the work unit and its source evidence. Run the agent review against the exact revision before requesting maintainer approval.
8. Report blockers and the review verdict. Leave the merge decision with the maintainer.

## Agent review before requesting approval

Run this as a separate pass after drafting. The executing agent can run both passes in the same chat. Begin the review with the work unit, the base and head commits, the actual diff, and the original sources. Treat the draft's summary and completed checkboxes as claims to verify. For code-only changes, trace the entry points, callers, permissions, and prior behavior that the diff affects.

1. **Scope and preservation.** Read the whole diff, including deletions, renamed paths, and generated files. Compare it with the request and adjacent records. Check that existing caveats, cross-links, stable IDs, and controls still have a home.
2. **Claim and source checks.** Trace each added or changed material claim to its ledger row and exact primary-source passage. Check publisher, product and actor scope, effective dates, exceptions, and supersession. Keep corroboration and Atlas suggestions in their proper evidence layers. Record inaccessible sources, unsupported wording, and unresolved evidence gaps.
3. **Publication and approval.** Check that the article, ledger, attestation, and exported status agree. Trace the changed publication paths and confirm the visible status and blockers. Check that missing approval or stale review evidence still blocks the applicable action and that edits invalidate approval for the earlier revision.
4. **Verification.** Run the applicable checks below and exercise the changed path. For changed gates, test both an accepted case and a rejected case. Record the results and any checks that remain open.
5. **Verdict.** Report `Ready for maintainer`, `Fix before merge`, or `Needs evidence` with the reviewed head SHA, file or source locators for findings, checks run, and remaining blockers. After fixes or a new commit, review the affected diff again and update the receipt to the new SHA.

An agent review leaves the independent-human declarations untouched. If a source remains blocked, record it and keep the affected record at the appropriate research stage. A distinct human must reopen the sources and sign the independent attestation to promote a record to **Human checked**.

## Hard versus soft gates
- **Hard (machine-verifiable):** Attestation exists for changed published-content records (`scripts/check-attestations.py`), required checklist sections are present, frontmatter passes Zod schema (`src/taxonomy.json`), double-ledger reference URL parity is confirmed, and build/link checks pass (`npm run build`).
- **Soft (human evidence review):** Whether the source supports the claim in context, is current, is correctly scoped by entity license, and is independently corroborated. No automated script can prove this.

## Local setup and verification tooling
Run once per fresh clone:
```powershell
# 1. Enable git pre-commit hook
git config core.hooksPath .githooks

# 2. Verify attestations and ledger parity
python scripts/check-attestations.py --all

# 3. Verify citation freshness & offline queues
python scripts/verify-citations.py --offline --all

# 4. Check for newly gazetted regulator circulars
python scripts/watch-regulators.py

# 5. Run MCP integration tests, fast-check property tests & dataset audit
npm test

# 6. Build static site, sync MCP/llms.txt datasets & validate all links
npm run build
```

## Publication policy
The Atlas is a public research reference. Draft and source-checked records may appear in the site, search and machine exports with their review stage and source blockers. Keep provisional claims labeled alongside their citations and outside compliance checklists. The five evidence layers distinguish attributed material from Atlas suggestions.

The site build, link checks, and content attestations run first. Pull requests that change content anywhere on the site, research ledgers, public exports, or publication controls then require a final maintainer decision on the checked revision. This includes new product pages and PRs from the Atlas publishing app. Telegram links to the PR, the Actions approval screen, and the downloadable site preview. Open the PR to read the changes and cited sources. Approve or reject under **Review deployments** in Actions, or use **Request changes** on the PR and leave the relevant notes. A change request from the owner holds the current revision. A revised commit runs the checks again and needs a fresh approval. Pages publishes from `main` and checks the attestations, citations, and regenerated exports before uploading the site. Feed watchers and corrections create triage items for consideration.

### Automatic corrections from private triage

A new factual correction from the report Worker starts the private `Private Atlas reader corrections` workflow. A drafting job opens the existing claim’s cited originals. A separate job uses a different model and reopens the source to verify the exact replacement, locator, scope, and caveats. It checks a single existing source-checked record at a time. Reports with inaccessible sources, unresolved applicability, or no supported correction stay open in private triage. The models cannot write to either repository.

The publisher verifies the review against the exact article, evidence, and attestation bytes, regenerates the public exports, and uses the Atlas publishing app to open a PR. The app must supply an authenticated review receipt for the exact base and head revision, with changes confined to the record and its exports. The app queues GitHub auto-merge, which requires the final owner decision and every other protected check. Enable **Allow auto-merge** in the public repository settings to use the queue. Private reports stay open while review is pending. The private issue records the public correction PR link. The private triage workflow checks for delayed merges hourly and closes reports only after confirming the matching Atlas App PR merged. Public PRs contain the sourced correction. The Worker encrypts the report before it reaches GitHub. Only the drafting job decrypts it in memory to locate the published passage. The models receive public Atlas and source text, and exported records contain only the sourced correction. Legacy plaintext reports stay in triage. Automated corrections carry the existing source-check status. Human checked remains a separate stage.

To activate, configure a private GitHub App installed only on `india-fintech-risk-atlas` with repository **Contents** and **Pull requests** read/write. Use the app’s bot login for `ATLAS_CORRECTION_BOT` in both repositories and set `ATLAS_CORRECTION_APP_CLIENT_ID` in private triage. In the private repo’s Actions secrets, set `ATLAS_CORRECTION_APP_PRIVATE_KEY`, `OPENROUTER_API_KEY`, and `ATLAS_TRIAGE_ENVELOPE_KEY`. Store the same 32-byte hexadecimal envelope key as a secret on the dedicated `atlas-report-triage` Worker. Deploy the encrypted Worker before enabling the private issue trigger. Install [the private issue workflow](../.github/templates/private-triage-correction.yml) as `.github/workflows/private-triage-correction.yml` on the private repo’s default branch. The two free model routes can be changed independently with `ATLAS_DRAFT_MODEL` and `ATLAS_REVIEW_MODEL` in private triage. The requests require zero-retention routing. An unavailable source, model, or GitHub check holds the report and leaves a link to the private run. Retry an open report with **Run workflow** and its issue number.

### Autonomous public UPI research

The private GitHub Actions caller in `.github/templates/private-upi-research.yml` checks RBI's UPI feed daily at 7:47 pm IST and rotates through existing UPI records on weekdays at 9:13 am IST. A new publication gets one source-checked section in the public UPI source guide and its matching research register. The freshness job can correct one existing claim against its cited original and updates the matching evidence row. It leaves the overall source-check date and human review status as they were.

The jobs receive public documents and public Atlas text. They have no reader issue access or report decryption key. Drafting and review use separate named free models. Each reads the original independently. An NPCI circular is downloaded once and independently opened from the same checksummed PDF in separate runners. The PDF stays in the short-lived private workflow artifact. The source guide publishes a verified brief, page locator, and issuer link. Unavailable sources, unsupported claims or mismatched review files produce no release. GitHub merges the checked Atlas App change after the owner approves and the required checks pass. For source-guide updates, both files must keep their original text and append the same bounded section. Code, taxonomy, navigation and publication rules remain under maintainer approval.

Install `.github/templates/private-upi-research.yml` as `.github/workflows/private-upi-research.yml` on the private triage repository's default branch after the public reusable workflow is merged. The existing OpenRouter and publishing App credentials are sufficient. A manual `freshness` run can supply one UPI record ID and the exact URL of an already cited source. For NPCI, an agent with a known public PDF URL can dispatch `npci-circular` or send the private `atlas-npci-circular` repository event with `client_payload.url`. The job downloads, reads, checks, and publishes the supported part of the announcement. If the first page is scanned, the job uses OCR. Member-only circulars and unreadable announcements are held. The job does not poll the NPCI circular index.

To resend a missing approval alert, open **Actions → Content approval notification → Run workflow** on `main` and enter the ID of the waiting **Validate site** run. The alert sends the GitHub approval link. After publication, the release message links directly to changed pages, source ledgers, code, docs, generated exports, and the full diff.

On a phone, use **Open PR in GitHub** in Telegram to read the changes or leave a comment. Use **Approve on GitHub (browser)** to open the Actions run and select **Review deployments → atlas-content-approval → Approve and deploy**. Telegram also alerts the repository owner when someone requests their formal GitHub PR review. That review happens on the PR.

To enable comment approval, store `ATLAS_APPROVAL_TOKEN` in the `atlas-comment-approval` GitHub environment restricted to `main`. Use a fine-grained token from the repository owner, limited to Atlas, with **Actions** read/write and **Pull requests** read. Then set the repository Actions variable `ATLAS_COMMENT_APPROVAL_ENABLED` to `true`. Telegram includes the exact `approved RUN_ID FULL_COMMIT_SHA` comment when it can identify the PR. Post it as a new conversation comment from the owner account. The workflow checks the owner, revision, run, and pending reviewer before submitting the decision to GitHub. A new revision requires a new comment. The standard checks run before an approval can be requested.

The public **Human checked** label requires the `reviewed` or `published` stage, a complete evidence ledger and checklist, an attestation by a distinct human reviewer for the exact article and evidence revision, and human merge approval. Use a stable reviewer identifier in the attestation and keep the link to the person's identity with maintainers. The site and exports show the status without a reviewer name. Readers should consult the original source for authoritative wording and applicability.

## Current source scope
Before research, read `docs/ARCHITECTURE_FREEZE.md`, `docs/OPERATOR_INTELLIGENCE.md`, `docs/EVIDENCE_LAYERS_AND_RIGHTS.md`, and `docs/CONTENT_SCHEMA.md`. Collect strictly across the 5 frozen evidence layers (`Regulatory`, `Industry practice`, `Community insight`, `Research & academic`, and `Atlas guidance`). A draft may be incomplete; never self-certify independent verification.
