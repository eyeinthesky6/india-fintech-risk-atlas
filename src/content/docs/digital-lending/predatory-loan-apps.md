---
title: Predatory Loan Apps, Data Scraping & Coercive Recovery
description: LEND-002 — Prohibited contact/photo/media access, non-consensual data harvesting, and abusive recovery practices.
recordId: LEND-002
products:
  - digital-lending
recordType: fraud-pattern
theme: social-engineering
lifecycle:
  - onboarding
  - monitoring
  - recovery
actors:
  - borrower
  - regulated-entity
  - lsp
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Predatory digital lending apps abuse Android permissions to scrape borrowers' contact lists, photo galleries, call logs, and SMS history during onboarding. On missed or even upcoming repayments, abusive recovery agents or rogue apps weaponise that harvested data to call/message relatives, send doctored images, or threaten borrowers.

RBI's *Digital Lending Directions, 2025* strictly restrict DLAs from accessing mobile phone resources such as files/media, contact lists, call logs, and telephony functions, limiting data collection to need-based, explicitly consented information.

## Impact

- **Borrowers:** Severe privacy violation, harassment, defamation, mental distress, and coerced repayment of inflated or unauthorised charges.
- **REs & Legitimate LSPs:** App-store takedowns, regulatory penalties, law-enforcement scrutiny, and reputational contagion across the entire digital lending sector.

## Common patterns

- **Excessive permission prompts:** App refuses to advance the loan application unless the user grants Contacts, Storage/Photos, and Call Log permissions.
- **One-time KYC bypass:** Camera/microphone/location accessed silently in the background instead of strictly once for onboarding/KYC with explicit consent.
- **Rogue recovery harassment:** Third-party agents call borrower contacts outside permitted hours or impersonate law-enforcement/court officials.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Regulated Entity (RE) / LSP | Desist from accessing mobile resources such as files/media, contact lists, call logs, and telephony functions; allow only one-time access to camera, microphone, location, or necessary onboarding resources with explicit consent <a href="#ref-1">[1]</a>. |
| Regulatory | Regulated Entity (RE) | Obtain explicit, auditable borrower consent for data collection, provide a clear option to revoke consent and delete data (except statutory retention), and disclose recovery agent details before contacting borrowers <a href="#ref-1">[1]</a>. |
| Atlas guidance | Regulated Entity (RE) | Run automated Android APK manifest/permission scans on every partner DLA release before production rollout and monitor complaint text for harassment, contact-calling, or impersonation keywords. |

## Watch-outs and validation

- **Legitimate lookalikes:** One-time camera/location access strictly during Video-KYC (V-KYC) or liveness verification, and OS-native file picker for manually uploading salary slips or bank statements.
- **Signals needed:** APK manifest permission diff, consent-log timestamp and revocation state, recovery-call timestamps, and grievance complaint tags.
- **Staging validation:** Inspect every candidate DLA APK build with automated permission linting; fail CI if `READ_CONTACTS`, `READ_CALL_LOG`, or broad media-read permissions are declared.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Reserve Bank of India (Digital Lending) Directions, 2025</em> (May 8, 2025), <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848">RBI Master Direction 12848 (May 8, 2025)</a>. Applies to REs and their outsourced LSPs/DLAs.</li>
</ol>
