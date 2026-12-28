---
title: Biller Onboarding, Fetch Validation & TSP Fund-Flow Boundaries
description: BBPS-001 - Preventing fake billers, bypassed bill-fetch checks, prepaid recharge spoofing, and TSP fund-flow violations.
recordId: BBPS-001
products:
  - bbps
recordType: preventive-control
theme: monitoring-mules-merchants
lifecycle:
  - onboarding
  - initiation
  - authorization
actors:
  - bbpou
  - bbpcu
  - payer
  - bank
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

In BBPS, **Biller Operating Units (BOUs)** onboard billers directly or via integrators, while **Customer Operating Units (COUs)** and **Agent Institutions** expose bill-pay screens to end users. Because **prepaid service recharges** also qualify as "bills" under the 2024 Directions, the ecosystem faces high-volume risks from misconfigured biller profiles, unvalidated payment amounts, fake utility/loan-repayment billers, and over-privileged **Technology Service Providers (TSPs)**.

The core structural safeguards are ensuring every biller is properly verified under NBBL rules, keeping bill initiation strictly anchored to a BBPS reference number, and enforcing absolute separation so **TSPs never handle funds**.

## Impact

- **Customers:** Risk paying fraudulent lookalike billers, overpaying due to stale/unvalidated fetch responses, or sending irreversible prepaid recharges to the wrong account.
- **BOUs & COUs:** Face NBBL penalties, settlement disputes, and regulatory enforcement if onboarded billers engage in fraud or TSPs touch customer money.
- **TSPs:** Operate strictly as certified software integrators; holding or netting funds violates the 2024 Master Direction.

## Common patterns

- **Impersonated biller categories:** Onboarding shell entities under misleading biller names (e.g. fake "credit card" or "electricity" billers) to collect scam proceeds.
- **Bypassing bill fetch/validation:** Letting a customer submit an arbitrary amount without linking the payment to a validated bill fetch or registered customer-biller identifier.
- **TSP pooling account:** Allowing a certified TSP to collect bill payments temporarily in its own current account before forwarding net totals to the BOU or biller.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | BBPCU (NBBL) | Enforce participation rules, technical standards, and strict prohibition preventing any funds from flowing through a TSP <a href="#ref-1">[1]</a>. |
| Regulatory | BBPCU / BBPOU | Ensure every BBPS transaction (including prepaid service recharges classified as bills) carries a unique BBPS reference number from the payment initiation stage <a href="#ref-1">[1]</a>. |
| Atlas guidance | BOU | Run periodic KYB re-verification and sudden-volume anomaly alerts on newly onboarded billers and sub-categories, especially loan-repayment and telecom/recharge SKUs. |
| Atlas guidance | COU / Agent Institution | Display the validated biller legal name, masked customer identifier, and fetched bill amount/due date before collecting payment authorization. |

## Watch-outs and validation

- **Legitimate lookalikes:** Seasonal surges in utility, education fee, or municipal tax bill payments right before statutory due dates.
- **Signals needed:** Biller onboarding KYC status, bill-fetch success/amount delta, BBPS reference ID presence, and TSP bank-account separation attestation.
- **Staging validation:** Attempt a payment request missing a valid BBPS reference number or pointing to an unverified biller ID, and confirm immediate rejection at the COU/BOU gateway.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction - Reserve Bank of India (Bharat Bill Payment System) Directions, 2024</em>, <code>RBI/DPSS/2023-24/111</code> (Feb 29, 2024; effective Apr 1, 2024), §§4, 6, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12616">RBI Master Direction 12616</a>.</li>
</ol>
