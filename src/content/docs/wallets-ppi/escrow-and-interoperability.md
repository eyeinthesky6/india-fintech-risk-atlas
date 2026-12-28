---
title: Non-Bank PPI Escrow & Interoperability Controls
description: PPI-002 - Protecting customer float in escrow accounts, escrow bank migration, and UPI/card interoperability obligations.
recordId: PPI-002
products:
  - wallets-ppi
recordType: preventive-control
theme: monitoring-mules-merchants
lifecycle:
  - settlement
  - reconciliation
  - processing
actors:
  - ppi-issuer
  - bank
  - npci
  - card-network
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Unlike bank-issued PPIs backed within NDTL, non-bank PPI issuers must deposit the entire outstanding balance collected from customers into an **escrow account** with a scheduled commercial bank. When migrating that escrow account from one bank to another, the transition must happen in a time-bound manner without leaving customer float unprotected.

At the same time, RBI mandates **interoperability** for Full-KYC PPIs so wallet holders can pay merchants and transfer funds across UPI and authorised card networks rather than staying trapped inside a closed bilateral network.

## Impact

- **Customers:** Risk losing access to stored balances or facing delayed payouts if a non-bank issuer commingles float or mismanages an escrow bank switch.
- **Non-bank PPI Issuers:** Risk licence suspension or regulatory penalties if end-of-day escrow balances fall below total customer liability.
- **Partner Banks & Networks:** Need clean technical and settlement isolation when integrating interoperable wallet rails.

## Common patterns

- **Float deficit during promotions:** Issuing promotional cashback credits funded out of customer escrow instead of a separate corporate marketing pool.
- **Unreconciled interoperability clearing:** Mismatches between the issuer's internal wallet ledger, UPI/card switch clearing reports, and bank escrow statements.
- **Incomplete escrow migration:** Splitting active settlements across old and new escrow banks during cutover without unified daily liability coverage.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | PPI Issuer (Non-bank) | Maintain total outstanding PPI balance in an escrow account with a scheduled commercial bank strictly following permissible deployment rules <a href="#ref-1">[1]</a>. |
| Regulatory | PPI Issuer (Non-bank) | Execute any shift of the escrow account between banks in a time-bound manner with full continuity of balance protection <a href="#ref-1">[1]</a>. |
| Regulatory | PPI Issuer | Maintain a documented interoperability policy and adhere to RBI/NPCI/card-network technical standards for interoperable Full-KYC PPIs <a href="#ref-1">[1]</a>. |
| Atlas guidance | PPI Issuer | Automate daily three-way reconciliation (`wallet sub-ledger liability == escrow bank balance + in-transit settlement`), alerting finance and compliance on any negative variance within 1 hour of batch close. |

## Watch-outs and validation

- **Legitimate lookalikes:** Temporary timing differences from T+1 UPI or card-network settlement receivables clearly tracked as in-transit reconciliation items.
- **Signals needed:** End-of-day wallet liability sum, bank escrow statement balance, pending UPI/card settlement receivables, and pending refunds/chargebacks.
- **Staging validation:** Inject a synthetic T+1 clearing delay and verify reconciliation classifies the variance as in-transit rather than a float shortfall, while flagging unbacked manual adjustments.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction on Prepaid Payment Instruments (PPIs)</em>, <code>RBI/DPSS/2021-22/82</code> (Aug 27, 2021; updated Sep 30, 2026), §§11, 12, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12156">RBI Master Direction 12156</a>.</li>
</ol>
