---
title: Payment Aggregator Escrow & Clearing Architecture
description: PA-OVERVIEW — PA licensing boundaries, escrow/nodal flows, merchant onboarding, and settlement responsibilities.
recordId: PA-OVERVIEW
products:
  - payment-aggregator
recordType: explainer
theme: overview
lifecycle:
  - onboarding
  - processing
  - settlement
  - reconciliation
actors:
  - payment-aggregator
  - merchant
  - acquirer-bank
  - issuer-bank
  - payer
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-29"
---

## What it is

A Payment Aggregator (PA) facilitates e-commerce sites and merchants to accept diverse payment instruments (UPI, cards, net banking, wallets) without each merchant integrating directly with banks. The PA collects customer funds into a dedicated **escrow account** (for non-bank PAs) with a scheduled commercial bank, holds them through the clearing window, and settles net proceeds to verified merchants within RBI timelines.

Unlike a Payment Gateway (PG), which only provides technology infrastructure without handling funds, a PA sits directly inside the fund flow and carries strict obligations for merchant due diligence, escrow maintenance, transaction monitoring, and settlement integrity.

## Impact

- **Merchants:** Rely on PAs for checkout uptime, timely T+1/T+2 payouts, and clear dispute/refund accounting.
- **PAs & Sponsor Banks:** Carry direct regulatory exposure for escrow shortfalls, shell-merchant laundering, prohibited category onboarding, and delayed merchant settlements.
- **Customers:** Depend on PAs to safeguard collected funds during the pre-settlement window and process timely refunds/reversals.

## Common patterns

- **Fund-flow boundary confusion:** Treating a non-bank PA as a pure technology PG to avoid escrow or CDD obligations.
- **Commingling risk:** Mixing PA corporate operating funds with merchant settlement funds inside a single bank account.
- **Unmonitored sub-merchant aggregation:** Onboarding marketplaces or resellers that route payments for undisclosed downstream sellers without KYC.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Payment Aggregator | Maintain collected customer funds in a dedicated escrow account with a scheduled commercial bank strictly for permitted credits and debits <a href="#ref-1">[1]</a>. |
| Regulatory | Payment Aggregator | Perform Customer Due Diligence (CDD), background verification, and website/business checks before enabling live merchant settlements <a href="#ref-1">[1]</a>. |
| Regulatory | Payment Aggregator | Reverse failed transactions and process customer compensation within RBI-prescribed TATs <a href="#ref-2">[2]</a>. |
| Atlas guidance | Payment Aggregator | Separate checkout PG routing, escrow ledger accounting, and merchant risk-monitoring teams with automated daily escrow-to-merchant-payable reconciliation. |

## Watch-outs and validation

- **Legitimate lookalikes:** Multi-vendor marketplaces holding legitimate split-settlement allocations and B2B SaaS platforms acting as authorised technical PGs without touching funds.
- **Signals needed:** Escrow balance snapshot, unsettled merchant payables ledger, pending refund queue, chargeback reserve balance, and merchant KYB status.
- **Staging validation:** Confirm escrow ledger invariants (`opening + collections - settlements - refunds - fees = closing`) on synthetic batch settlement files before live deployment.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction on Regulation of Payment Aggregators</em>, <code>RBI/DPSS/2025-26/141</code> (Sep 15, 2025), <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896">RBI Master Direction 12896 (Updated Nov 11, 2026)</a>. Applies to authorised bank and non-bank PAs.</li>
  <li id="ref-2">Reserve Bank of India, <em>Harmonisation of Turn Around Time (TAT) and customer compensation for failed transactions</em>, <code>RBI/2019-20/67</code> (Sep 20, 2019), <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0">RBI Notification 11693</a>. <strong>Superseded (Dec 24, 2026):</strong> consolidated into RBI <em>Digital Payments - Customer Protection Directions, 2026</em>, <code>RBI/DPSS/2026-27/484</code>, §4 / Table 1, <a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&amp;Mode=0">RBI Notification 13807</a>.</li>
</ol>
