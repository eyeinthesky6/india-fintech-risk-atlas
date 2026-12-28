---
title: Merchant Transaction Laundering & MCC Misuse
description: PA-002 — Routing high-risk or prohibited payments (betting, illegal lending, crypto) through approved e-commerce MIDs.
recordId: PA-002
products:
  - payment-aggregator
recordType: fraud-pattern
theme: monitoring-mules-merchants
lifecycle:
  - onboarding
  - processing
  - monitoring
actors:
  - payment-aggregator
  - merchant
  - acquirer-bank
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Transaction laundering occurs when an undisclosed or prohibited business (such as illegal real-money betting, unlicensed lending, or adult/counterfeit goods) funnels its customer collections through a Payment Aggregator (PA) account approved for a benign Merchant Category Code (MCC) such as education, IT consulting, or apparel e-commerce.

Because the checkout API is embedded via hidden redirects, iframes, or dynamic payment links, the true source of traffic is obscured unless the PA inspects HTTP referrers, behavioral volume patterns, and recurring post-onboarding site content.

## Impact

- **PAs & Acquirers:** Severe PMLA/regulatory penalties, loss of PA authorisation or card-network fines, cybercell freeze notices on escrow/nodal pools, and reputational fallout.
- **Customers:** Unprotected payments routed to illegal or predatory platforms with high fraud rates and no legitimate refund path.

## Common patterns

- **Payment-link cloaking:** Clean e-commerce site approved during onboarding; real collections happen via standalone payment links sent inside Telegram/WhatsApp groups.
- **Round-amount gaming bursts:** Declared apparel/edtech merchant suddenly processes 24×7 round-value transactions (₹100, ₹500, ₹1,000, ₹5,000) with high night-time volume and near-zero refund rates.
- **Sub-merchant pass-through:** Approved reseller aggregates payments on behalf of dozens of undisclosed third-party websites using a single MID.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Payment Aggregator | Ensure onboarded merchants do not transact outside approved business scope or prohibited/illegal categories, and perform ongoing merchant monitoring <a href="#ref-1">[1]</a>. |
| Regulatory | Payment Aggregator | Maintain transaction-level audit trails and report suspicious activity as required under applicable AML/PMLA obligations <a href="#ref-1">[1]</a>. |
| Atlas guidance | Payment Aggregator | Alert on MCC mismatches: sudden volume spikes, round-amount concentration, abnormal 24×7/late-night activity, unusual HTTP referrers, and high payer-diversity with near-zero cart metadata. |
| Atlas guidance | Payment Aggregator | Perform periodic test purchases and automated referrer/domain-drift checks to verify checkout traffic originates from the approved domain. |

## Watch-outs and validation

- **Legitimate lookalikes:** Festival flash sales, digital donation drives with fixed tiers (₹500/₹1,000), and ticketing/event portals with bursty off-hours traffic.
- **Signals needed:** HTTP referrer URL, declared MCC vs. actual SKU/amount distribution, hour-of-day histogram, unique payer-to-ticket ratio, and refund/dispute ratio.
- **Staging validation:** Inject a synthetic sudden shift from daytime varied retail tickets to round-number late-night bursts from an unregistered referrer domain; confirm risk alert and settlement-hold trigger.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction on Regulation of Payment Aggregators</em>, <code>RBI/DPSS/2025-26/141</code> (Sep 15, 2025), <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896">RBI Master Direction 12896 (Updated Nov 11, 2026)</a>. Applies to authorised bank and non-bank PAs.</li>
</ol>
