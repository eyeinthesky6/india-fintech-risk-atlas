---
title: Non-Bank BBPOU Escrow Account & Settlement Controls
description: BBPS-002 - Exclusive BBPS escrow accounts for non-bank BBPOUs, PA equivalence, permitted credits/debits, and sponsor banks.
recordId: BBPS-002
products:
  - bbps
recordType: preventive-control
theme: monitoring-mules-merchants
lifecycle:
  - settlement
  - reconciliation
actors:
  - bbpou
  - bbpcu
  - payment-aggregator
  - bank
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Under Section 7 of RBI's 2024 BBPS Directions, a **non-bank BBPOU** acts as a Payment Aggregator (PA) when collecting funds from customers or settling funds with billers. Therefore, it must open and maintain a dedicated **escrow account with a Scheduled Commercial Bank exclusively for BBPS transactions**, separate from general operating accounts or non-BBPS merchant collections.

Settlement with NBBL is facilitated via a **Sponsor Bank** (a Scheduled Commercial Bank). Eligible credits and debits into a COU's BBPS escrow account are tightly restricted—principally credit of funds collected from customers and debit towards settlement of BBPS transactions.

## Impact

- **Non-bank BBPOUs:** Face immediate compliance breaches and PA/BBPS authorisation risk if non-BBPS funds commingle inside the BBPS escrow account or payouts stall.
- **Billers & Customers:** Depend on ring-fenced escrow balances and NBBL's guaranteed settlement to prevent credit disruption during a BBPOU outage or insolvency.
- **Sponsor Banks:** Carry operational monitoring duties over settlement timing and funding adequacy.

## Common patterns

- **Commingled PA + BBPS escrow:** Using a single general PA escrow account for both e-commerce checkouts and BBPS bill collections without RBI-mandated segregation.
- **Unauthorised debits:** Routing vendor invoices, agent commissions, or promotional marketing costs directly out of the BBPS escrow balance.
- **Late sponsor-bank funding:** Missing NBBL clearing cut-off windows and triggering settlement exception alerts.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Non-bank BBPOU | Open and maintain an escrow account with a Scheduled Commercial Bank exclusively for BBPS transactions <a href="#ref-1">[1]</a>. |
| Regulatory | Non-bank BBPOU (COU) | Restrict escrow inflows and outflows strictly to eligible credits (funds collected from customers) and eligible debits (settlement of BBPS transactions) <a href="#ref-1">[1]</a>. |
| Regulatory | Sponsor Bank / BBPCU | Facilitate timely settlement between non-bank BBPOUs and NBBL so all routed transactions retain guaranteed settlement <a href="#ref-1">[1]</a>. |
| Atlas guidance | Non-bank BBPOU | Reconcile COU collection totals, BBPS escrow balance, NBBL settlement advice, and refund/reversal queues daily, blocking non-whitelisted debit beneficiaries automatically via bank API rules. |

## Watch-outs and validation

- **Legitimate lookalikes:** Temporary positive buffers held strictly for in-flight T+1 reversals or weekend clearing cycles with scheduled commercial banks.
- **Signals needed:** Escrow bank statement feed, eligible credit/debit code tags, NBBL clearing report, sponsor-bank payout status, and unsettled bill-pay liability.
- **Staging validation:** Replay a synthetic clearing file containing an ineligible vendor-payout debit line and confirm reconciliation flags and blocks the movement before bank execution.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction - Reserve Bank of India (Bharat Bill Payment System) Directions, 2024</em>, <code>RBI/DPSS/2023-24/111</code> (Feb 29, 2024; effective Apr 1, 2024), §§4.h, 6.a, 7, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12616">RBI Master Direction 12616</a>.</li>
</ol>
