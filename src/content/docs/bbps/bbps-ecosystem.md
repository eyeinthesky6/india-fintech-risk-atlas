---
title: Bharat Bill Payment System (BBPS) Architecture
description: BBPS-OVERVIEW - BBPCU (NBBL), BOU/COU roles, Agent Institutions, TSP boundaries, and mandatory authorisation rules.
recordId: BBPS-OVERVIEW
products:
  - bbps
recordType: explainer
theme: overview
lifecycle:
  - onboarding
  - initiation
  - processing
  - settlement
actors:
  - bbpcu
  - bbpou
  - bank
  - payment-aggregator
  - payer
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-29"
---

## What it is

The **Bharat Bill Payment System (BBPS)** is India's integrated, interoperable bill payment platform operated by **NPCI Bharat BillPay Limited (NBBL)** as the **Bharat Bill Pay Central Unit (BBPCU)**. Effective April 1, 2024, RBI's revised BBPS Directions govern a tiered network connecting customers and billers through **Customer Operating Units (COUs)**, **Biller Operating Units (BOUs)**, certified **Agent Institutions**, **Sponsor Banks** (for non-bank settlement), and certified **Technology Service Providers (TSPs)**.

BBPS covers both recurring and non-recurring bill notices, as well as **prepaid service recharges**. Every transaction routed through BBPS must carry a unique **BBPS reference number** from the payment initiation stage, and **no funds in the system are permitted to flow through any TSP**.

## Impact

- **Customers:** Gain standardised bill fetch, guaranteed clearing, unique reference tracking, and centralised dispute redressal across apps and physical outlets.
- **BBPOUs (Banks & Non-banks):** Carry strict obligations for escrow isolation, biller/agent oversight, and SLA compliance under NBBL operating rules.
- **Ecosystem:** Eliminates fragmented, unmonitored bilateral bill-collection pipes that lacked uniform reversal timelines or fraud accountability.

## Common patterns

- **Unauthorised off-BBPS collection:** Operating a multi-biller payment aggregation system outside BBPS without explicit PSS Act, 2007 authorisation.
- **TSP touching funds:** Routing customer bill-payment collections or biller payouts through a TSP's bank account instead of strictly through NBBL and authorised BBPOU escrow/settlement accounts.
- **Missing reference linkage:** Failing to propagate the BBPS reference number end-to-end across customer receipts, support tickets, and reconciliation files.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | BBPCU (NBBL) | Set participation rules and technical standards, guarantee settlement of all routed transactions, ensure every transaction carries a BBPS reference number from initiation, and ensure no funds flow through any TSP <a href="#ref-1">[1]</a>. |
| Regulatory | BBPOU (COU / BOU) | Restrict bill payment system participation strictly to authorised entities under the PSS Act, 2007 and adhere to BBPCU operating rules <a href="#ref-1">[1]</a>. |
| Regulatory | BBPOU (COU / BOU) | Handle failed bill-payment transactions within the auto-reversal timelines prescribed under RBI's TAT harmonisation framework <a href="#ref-2">[2]</a>. |
| Atlas guidance | BBPOU / Agent Institution | Surface the BBPS reference number prominently on payment confirmation screens, SMS/email receipts, and automated support lookup APIs. |

## Watch-outs and validation

- **Legitimate lookalikes:** Direct payment pages operated solely by a single utility or merchant collecting its own bills (explicitly exempt from third-party bill-system authorisation).
- **Signals needed:** BBPS reference number, COU/BOU participant IDs, Agent Institution ID, sponsor bank settlement status, and TSP API integration logs.
- **Staging validation:** Execute synthetic bill-fetch and bill-pay flows in NBBL sandbox; confirm the BBPS reference number is persisted unchanged across COU, BOU, receipt UI, and clearing logs, and verify zero funds route through TSP accounts.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction - Reserve Bank of India (Bharat Bill Payment System) Directions, 2024</em>, <code>RBI/DPSS/2023-24/111</code> (Feb 29, 2024; effective Apr 1, 2024), §§1, 3, 4, 5, 6, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12616">RBI Master Direction 12616</a>.</li>
  <li id="ref-2">Reserve Bank of India, <em>Harmonisation of Turn Around Time (TAT) and customer compensation for failed transactions</em>, <code>RBI/2019-20/67</code> (Sep 20, 2019), Annex, <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&amp;Mode=0">RBI Notification 11693</a>. <strong>Superseded (Dec 24, 2026):</strong> consolidated into RBI <em>Digital Payments - Customer Protection Directions, 2026</em>, <code>RBI/DPSS/2026-27/484</code>, §4 / Table 1, <a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&amp;Mode=0">RBI Notification 13807</a>.</li>
</ol>
