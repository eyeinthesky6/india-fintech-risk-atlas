---
title: Digital Lending Ecosystem — REs, LSPs & DLAs
description: LEND-OVERVIEW — Architecture and risk boundaries across Regulated Entities, Lending Service Providers, and Digital Lending Apps.
recordId: LEND-OVERVIEW
products:
  - digital-lending
recordType: explainer
theme: overview
lifecycle:
  - onboarding
  - processing
  - settlement
  - servicing
actors:
  - regulated-entity
  - lsp
  - borrower
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Indian digital lending separates licensed lenders (**Regulated Entities / REs** — banks and NBFCs) from technology and distribution partners (**Lending Service Providers / LSPs**) and customer-facing apps (**Digital Lending Apps / DLAs**). Under RBI's *Digital Lending Directions, 2025* (which consolidated earlier 2022 guidelines and 2023 DLG rules), all loan disbursements and repayments must flow **directly** between the borrower's bank account and the RE's bank account—without passing through an LSP's pool account.

## Impact

- **Borrowers:** Rely on clear lender identity, transparent Annual Percentage Rate (APR) disclosures, strict data privacy, and fair recovery practices.
- **REs (Banks/NBFCs):** Remain fully responsible for every outsourced function performed by an LSP/DLA, including KYC, underwriting, data security, and collections conduct.
- **LSPs:** Face immediate partnership termination and enforcement risk for undisclosed charges, excessive mobile-data scraping, or pool-account handling.

## Common patterns

- **Blurred lender accountability:** Borrower sees only the DLA brand and does not know which RBI-regulated bank or NBFC actually holds the loan.
- **Multi-lender marketplace steering:** An LSP aggregates multiple RE offers without showing all matching offers neutrally or disclosing which lender pays higher commissions.
- **Unregistered / shadow DLAs:** Unauthorized apps impersonate licensed NBFCs using copied names or stale NOC letters.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Regulated Entity (RE) | Retain full compliance and supervisory responsibility for all activities outsourced to LSPs/DLAs and disclose active LSPs/DLAs publicly on the RE website <a href="#ref-1">[1]</a>. |
| Regulatory | Regulated Entity (RE) / LSP | Route all disbursements and repayments directly between the borrower's and RE's bank accounts without third-party pool/pass-through accounts <a href="#ref-1">[1]</a>. |
| Regulatory | Regulated Entity (RE) | Provide a dedicated grievance redressal officer for both RE and LSP channels and ensure loan-disbursal disclosures include a Key Fact Statement (KFS) <a href="#ref-1">[1]</a>. |
| Atlas guidance | Regulated Entity (RE) | Maintain a live inventory of every LSP/DLA package name, APK signing hash, and approved store listing; audit partner UI flows quarterly against approved KFS and consent templates. |

## Watch-outs and validation

- **Legitimate lookalikes:** Co-lending arrangements between two REs using regulated escrow mechanisms, and statutory-only exceptions explicitly permitted by RBI Directions.
- **Signals needed:** RE-LSP contract ID, DLA package name/URL, disbursement UTR destination check, KFS delivery timestamp, and nodal grievance officer link.
- **Staging validation:** Confirm every loan flow displays the RE name prominently prior to acceptance and verifies disbursement account ownership before payout.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Reserve Bank of India (Digital Lending) Directions, 2025</em> (May 8, 2025), <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848">RBI Master Direction 12848 (May 8, 2025)</a>. Consolidates Digital Lending Guidelines (2022) and Default Loss Guarantee Guidelines (2023); applies to commercial banks, UCBs, StCBs, DCCBs, AIFIs, and NBFCs.</li>
</ol>
