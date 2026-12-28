---
title: Key Fact Statement (KFS), APR Deception & Hidden Charges
description: LEND-004 — Missing or misleading KFS, understated APR, undisclosed penal/third-party fees, and cooling-off violations.
recordId: LEND-004
products:
  - digital-lending
recordType: operational-failure
theme: social-engineering
lifecycle:
  - onboarding
  - servicing
  - dispute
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

A Key Fact Statement (KFS) summarises the true, all-inclusive cost of a digital loan in standardised plain language before the borrower signs—including the **Annual Percentage Rate (APR)**, repayment schedule, penal charges, cooling-off/look-up period, and grievance officer details.

APR deception and hidden-charge failures happen when a DLA advertises a low flat monthly rate, omits mandatory third-party/insurance/platform fees from the APR calculation, buries the KFS behind post-disbursal screens, or blocks borrowers from exercising the penalty-free cooling-off window.

## Impact

- **Borrowers:** Significantly higher effective borrowing cost than advertised, surprise deductions at disbursal, and unexpected exit penalties.
- **REs & LSPs:** Regulatory enforcement for unfair lending practices, forced fee refunds, Ombudsman escalations, and loss of borrower trust.

## Common patterns

- **Flat-rate vs. APR headline:** App markets "1.5% per month" prominently while omitting processing fees, broken-period interest, and GST that push true APR far higher.
- **Pre-checked add-ons:** Credit-shield insurance, legal-help packages, or credit-report subscriptions bundled silently into the disbursed principal.
- **Missing cooling-off exit:** Borrower tries to cancel within the look-up period but is charged foreclosure penalties instead of only proportionate APR plus principal.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Regulated Entity (RE) | Deliver a standardised Key Fact Statement (KFS) to the borrower **before** executing the loan contract, including all-inclusive APR, recovery mechanism, grievance officer, and cooling-off period <a href="#ref-1">[1]</a>. |
| Regulatory | Regulated Entity (RE) | Ensure no fee or charge not disclosed in the KFS is levied at any stage of the loan, and allow borrowers a penalty-free cooling-off/look-up period (paying only principal and proportionate APR) <a href="#ref-1">[1]</a>. |
| Atlas guidance | Regulated Entity (RE) | Generate KFS PDFs deterministically from the core LMS (never hardcoded in LSP UI), prohibit pre-checked add-on checkboxes, and archive signed KFS delivery hashes before triggering disbursal. |

## Watch-outs and validation

- **Legitimate lookalikes:** Optional borrower-selected insurance or value-added services where consent is explicitly opt-in, separately priced, and transparently included in the KFS.
- **Signals needed:** KFS generation timestamp, KFS hash, borrower acknowledgement timestamp, disbursal timestamp (must be strictly *after* KFS ack), APR formula inputs, and cooling-off request flag.
- **Staging validation:** Confirm the loan engine blocks disbursal if KFS acknowledgement timestamp is missing, and verify an automated APR unit test includes processing fees and insurance add-ons accurately.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Reserve Bank of India (Digital Lending) Directions, 2025</em> (May 8, 2025), <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848">RBI Master Direction 12848 (May 8, 2025)</a>. Applies to REs and their outsourced LSPs/DLAs.</li>
</ol>
