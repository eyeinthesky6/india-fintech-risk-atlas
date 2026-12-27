---
title: Commercial & Corporate Card Misappropriation & Controls
description: CARD-006 — Corporate card misuse, unauthorised employee spend, shared-card leakage, and limit controls.
recordId: CARD-006
products:
  - cards
recordType: preventive-control
theme: monitoring-mules-merchants
lifecycle:
  - onboarding
  - authorization
  - monitoring
  - servicing
actors:
  - issuer-bank
  - cardholder
  - merchant
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Commercial and corporate cards carry significantly higher credit limits than retail cards and are routinely used for cloud infrastructure, ad spend, travel, and vendor payments. Risk arises when physical or virtual card numbers are shared across teams, former employees retain access, or issuer/corporate portals lack granular MCC, merchant, and per-transaction spend caps.

## Impact

- **Corporate / Business Entity:** Direct balance-sheet loss from unapproved employee spend, leaked cloud/ad credentials, or vendor overbilling, often discovered only at monthly statement close.
- **Issuer Banks:** Elevated credit-default risk if large misappropriated balances are disputed or unpaid, plus regulatory scrutiny over commercial card issuance and conduct controls.

## Common patterns

- **Shared virtual card in chat/docs:** Teams paste PAN/CVV into Slack, email, or spreadsheets for shared SaaS subscriptions, leaking credentials when staff exit.
- **Post-exit spend:** Card remains active after employee offboarding because HR termination is not synced with issuer card controls.
- **MCC creep & personal spend:** Corporate cards permitted across unrestricted merchant categories get used for personal retail, gaming, or wallet top-ups.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Issuer Bank | Ensure commercial credit cards follow RBI issuance, conduct, billing, and channel-control requirements under the Card Master Direction <a href="#ref-1">[1]</a>. |
| Regulatory | Issuer Bank | Enforce two-factor authentication for domestic CNP transactions and risk-based validation for non-recurring cross-border CNP transactions <a href="#ref-2">[2]</a>. |
| Atlas guidance | Corporate / Program Manager | Issue single-purpose virtual cards per vendor/budget with strict MCC locks, monthly hard caps, and auto-expiry dates rather than sharing physical cards. |
| Atlas guidance | Issuer Bank / Corporate | Tie card revocation directly to HR offboarding workflows and trigger real-time alerts for new-merchant, after-hours, or international spend spikes. |

## Watch-outs and validation

- **Legitimate lookalikes:** Quarter-end ad-spend bursts, annual SaaS renewals, and unplanned executive travel outside standard working hours.
- **Signals needed:** Employee status flag, MCC code, merchant ID, card type (single-use virtual vs. physical), and budget-vs-actual variance.
- **Staging validation:** Test an off-MCC charge and an over-cap auth on a sandbox virtual card; confirm real-time decline and instant admin notification.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction – Credit Card and Debit Card – Issuance and Conduct Directions, 2022</em>, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12300">RBI Master Direction 12300</a>.</li>
  <li id="ref-2">Reserve Bank of India, <em>Authentication Mechanisms for Digital Payment Transactions Directions, 2025</em>, <code>RBI/2025-26/79</code> (Sep 25, 2025), <a href="https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&Mode=0">RBI Notification 12898</a>.</li>
</ol>
