---
title: Default Loss Guarantee (DLG/FLDG) 5% Cap & Controls
description: LEND-001 — Portfolio DLG cap breaches, ineligible guarantee forms, dynamic-pool loopholes, and disclosure gaps.
recordId: LEND-001
products:
  - digital-lending
recordType: preventive-control
theme: policy
lifecycle:
  - onboarding
  - monitoring
  - recovery
actors:
  - regulated-entity
  - lsp
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

A Default Loss Guarantee (DLG, formerly called FLDG) is a contractual arrangement under which a Lending Service Provider (LSP) or another Regulated Entity (RE) guarantees to compensate an RE for losses due to default up to a specified percentage of a loan portfolio. Under RBI's *Digital Lending Directions, 2025*, DLG is permitted only when it stays strictly within a **5% cap**, uses approved collateral forms, covers fixed identifiable loan pools, and follows monthly public disclosure rules.

## Impact

- **Regulated Entity (RE):** Exceeding the 5% cap or using non-permitted structures triggers synthetic-securitisation/loan-participation reclassification, capital-adequacy penalties, and regulatory enforcement.
- **LSP / Credit System:** Uncollateralised or excessive guarantees mask weak underwriting quality and concentrate systemic default risk on undercapitalised fintech balance sheets.

## Common patterns

- **Side-letter over-guarantee:** Primary contract states 5% DLG, while a separate marketing fee, tech-service deduction, or escrow top-up effectively shifts >5% of default losses back to the LSP.
- **Dynamic rolling pool:** Applying the 5% cap to a continuously replenishing pool instead of a fixed, identifiable disbursed portfolio.
- **Delayed invocation:** Waiting past 120 days of default to invoke DLG to conceal portfolio NPA deterioration.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Regulated Entity (RE) | Cap total DLG cover at **5%** of the total disbursed amount of any specified, fixed, identifiable loan portfolio <a href="#ref-1">[1]</a>. |
| Regulatory | Regulated Entity (RE) | Accept DLG only from an eligible LSP (incorporated under the Companies Act, 2013) or another RE, strictly as **cash**, **fixed deposit with lien**, or **scheduled commercial bank guarantee** <a href="#ref-1">[1]</a>. |
| Regulatory | Regulated Entity (RE) | Invoke DLG within **120 days** of default (unless regularised/repaid) and publish portfolio-wise DLG disclosures on the RE website monthly (within 7 working days of month-end) <a href="#ref-1">[1]</a>. |
| Atlas guidance | Regulated Entity (RE) | Reconcile all LSP fee/deduction side-agreements quarterly to catch disguised loss-sharing, lock portfolio IDs at cohort close, and automate day-90 pre-invocation alerts. |

## Watch-outs and validation

- **Legitimate lookalikes:** Genuine variable performance-linked origination commissions tied to verified compliance or servicing KPIs (not loan defaults).
- **Signals needed:** Fixed cohort portfolio ID, total disbursed principal, DLG collateral type/lien status, DPD aging bucket, and website disclosure publication timestamp.
- **Staging validation:** Verify cohort monitoring alerts if cumulative DLG claim + reserve exceeds 5.0% of cohort disbursed amount or any defaulted account nears 120 DPD uninvoked.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Reserve Bank of India (Digital Lending) Directions, 2025</em> (May 8, 2025), <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848">RBI Master Direction 12848 (May 8, 2025)</a>. Incorporates and supersedes the June 2023 DLG Guidelines.</li>
</ol>
