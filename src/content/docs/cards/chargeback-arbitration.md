---
title: Card Chargebacks, Friendly Fraud & Arbitration
description: CARD-005 — Chargeback workflows, friendly/first-party fraud, failed-debit auto-reversals, and pre-arbitration.
recordId: CARD-005
products:
  - cards
recordType: recovery-process
theme: reconciliation-disputes-protection
lifecycle:
  - reconciliation
  - investigation
  - dispute
  - recovery
actors:
  - cardholder
  - merchant
  - payment-aggregator
  - acquirer-bank
  - issuer-bank
  - card-network
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-29"
---

## What it is

A card chargeback reverses a settled transaction from the acquirer/merchant back to the issuer on behalf of a cardholder disputing fraud, non-delivery, or billing errors. Disputes escalate through defined card-network cycles (**first chargeback → representment → pre-arbitration → arbitration**).

**Friendly (first-party) fraud** occurs when a genuine cardholder authorises a purchase (often passing 3DS/AFA) and later files a "fraud" or "goods not received" chargeback to obtain a refund without returning goods or contacting the merchant.

## Impact

- **Merchants & PAs:** Revenue loss plus non-refundable chargeback/arbitration fees, working-capital freezes, and risk of network monitoring programs if chargeback ratios breach thresholds.
- **Issuer & Acquirer Banks:** High manual dispute-ops costs, statutory ₹100/day delay penalties for failed-debit reversals beyond T+5, and arbitration penalties on weak evidence packets.

## Common patterns

- **AFA-authenticated "fraud" claims:** Cardholder disputes an OTP/biometric-verified domestic purchase as unauthorised.
- **Descriptor confusion:** Merchant billing name differs from storefront brand, triggering unintended disputes.
- **Auto-reversal vs. chargeback overlap:** A merchant refunds or the bank auto-reverses a failed debit at the same time a chargeback is filed, risking double credits if not reconciled.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Issuer / Acquirer Bank | Auto-reverse failed POS and e-commerce card transactions within T+5 days; pay ₹100/day compensation proactively for delays beyond T+5 <a href="#ref-1">[1]</a>. |
| Regulatory | Issuer Bank | Provide a clear billing-dispute redressal mechanism and transparent resolution timelines for cardholders <a href="#ref-2">[2]</a>. |
| Atlas guidance | Merchant / Payment Aggregator | Use clear statement descriptors matching the storefront brand, retain signed delivery proofs/IP/device/3DS logs for representment, and cross-check refunds before contesting chargebacks. |
| Atlas guidance | Acquirer / Issuer Bank | Track repeat dispute rates per cardholder and merchant MID separately to distinguish friendly-fraud patterns from merchant fulfillment failures. |

## Watch-outs and validation

- **Legitimate lookalikes:** Household family members using a shared card without telling the primary holder, forgotten auto-renewing subscriptions, and delayed courier scans.
- **Signals needed:** Network reason code, 3DS ECI/authentication timestamp, refund ARN, delivery confirmation, and prior dispute history.
- **Staging validation:** Simulate a failed debit followed by both auto-reversal and manual refund check to confirm no double-credit occurs.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Harmonisation of Turn Around Time (TAT) and customer compensation for failed transactions</em>, <code>RBI/2019-20/67</code> (Sep 20, 2019), <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0">RBI Notification 11693</a>. <strong>Superseded (Dec 24, 2026):</strong> consolidated into RBI <em>Digital Payments - Customer Protection Directions, 2026</em>, <code>RBI/DPSS/2026-27/484</code>, §4 / Table 1, <a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&amp;Mode=0">RBI Notification 13807</a>.</li>
  <li id="ref-2">Reserve Bank of India, <em>Master Direction – Credit Card and Debit Card – Issuance and Conduct Directions, 2022</em>, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12300">RBI Master Direction 12300</a>.</li>
</ol>
