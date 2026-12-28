---
title: Automated BIN Attacks & Card Velocity Bursts
description: CARD-003 — Automated PAN guessing, expiry/CVV enumeration, and low-value card-testing bursts.
recordId: CARD-003
products:
  - cards
recordType: fraud-pattern
theme: monitoring-mules-merchants
lifecycle:
  - initiation
  - authorization
  - monitoring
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
lastSourceCheck: "2026-12-28"
---

## What it is

A Bank Identification Number (BIN) attack uses automated scripts to enumerate valid card numbers (passing Luhn checks), expiry dates, and CVV combinations against vulnerable merchant checkout forms or donation pages. Attackers probe with zero-value authorisations or low-value purchases to confirm live cards before monetising them through high-value CNP transactions or resale.

## Impact

- **Customer:** Unauthorised charges once a live card is guessed, unexpected SMS/OTP fatigue, and card replacement inconvenience.
- **Merchants & PAs:** Inflated authorisation fees, gateway suspension risks from excessive decline ratios, and network excessive-testing penalties.
- **Issuer Banks:** Switch load spikes, wasted SMS/AFA delivery spend, and false-positive declines on genuine cardholders under the same BIN.

## Common patterns

- **High-velocity sequential PAN probing:** Hundreds of auth requests per minute sharing the same 6–8 digit BIN, IP block, or user-agent with slight last-digit increments.
- **Donation / digital-trial abuse:** Attackers target low-friction checkout pages lacking CAPTCHA, rate limiting, or CVV retry caps.
- **Distributed botnet throttling:** Requests spread slowly across residential proxies and multiple low-risk merchants to stay beneath per-IP limits.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Issuer Bank | Enforce two-factor authentication with a dynamic factor for domestic CNP transactions and risk-based validation for non-recurring cross-border CNP transactions <a href="#ref-1">[1]</a>. |
| Regulatory | Payment Aggregator / Merchant | Avoid storing raw PAN/CVV and migrate recurring/saved checkouts to CoFT tokens to reduce exposure <a href="#ref-2">[2]</a>. |
| Atlas guidance | Payment Aggregator / Acquirer | Add checkout bot challenges (e.g. invisible Turnstile/reCAPTCHA), rate-limit auth attempts per IP/device/BIN prefix, and auto-pause checkout endpoints on sudden decline-ratio spikes. |
| Atlas guidance | Issuer Bank | Score sequential BIN/expiry/CVV failure clusters separately from single-card declines so legitimate cardholders on the same BIN are not blanket-blocked. |

## Watch-outs and validation

- **Legitimate lookalikes:** Corporate card batches issued sequentially during bulk onboarding, flash sales causing high concurrent checkout volume, and recurring billing retries after salary day.
- **Signals needed:** BIN prefix, auth decline reason code, IP/ASN reputation, device fingerprint, inter-arrival timing, and checkout form dwell time.
- **Staging validation:** Replay sequential synthetic test cards against a staging checkout form and confirm rate-limiting and bot challenges trigger before switching requests reach the acquirer.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Authentication Mechanisms for Digital Payment Transactions Directions, 2025</em>, <code>RBI/2025-26/79</code> (Sep 25, 2025), <a href="https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&Mode=0">RBI Notification 12898</a>.</li>
  <li id="ref-2">Reserve Bank of India, <em>Tokenisation – Card Transactions (CoFT)</em>, <code>CO.DPSS.POLC.No.S-516/02-14-003/2021-22</code> (2021), <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12159&Mode=0">RBI Notification 12159</a>.</li>
</ol>
