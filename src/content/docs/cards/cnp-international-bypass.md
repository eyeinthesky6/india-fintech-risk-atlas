---
title: Card-Not-Present (CNP) International AFA Bypass
description: CARD-002 — Cross-border e-commerce transactions bypassing domestic 2FA/AFA and issuer risk-based controls.
recordId: CARD-002
products:
  - cards
recordType: fraud-pattern
theme: identity-auth
lifecycle:
  - authentication
  - authorization
  - monitoring
  - dispute
actors:
  - cardholder
  - issuer-bank
  - card-network
  - merchant
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Domestic Indian Card-Not-Present (CNP) transactions mandate two-factor Additional Factor of Authentication (AFA) with a dynamic factor. Many overseas merchants do not enforce 3DS/AFA, allowing compromised Indian card details (PAN, expiry, CVV) to be charged internationally without an OTP or biometric challenge if international e-commerce usage is enabled on the card.

Under RBI's 2025 Authentication Directions, card issuers are additionally required to apply risk-based authentication and validation checks for non-recurring, cross-border CNP transactions (effective October 1, 2026).

## Impact

- **Customer:** Sudden high-value foreign-currency debits with no interactive prompt, plus FX markup and dispute-resolution friction.
- **Issuer Banks:** Direct fraud loss exposure, higher chargeback volumes on non-3DS merchants, and regulatory accountability where systemic authentication or control gaps exist.

## Common patterns

- **Credential stuffing on foreign merchants:** Compromised card numbers are tested with low-value overseas digital goods purchases before high-value cash-outs.
- **Dormant international flag:** A cardholder who turned on international e-commerce for a past trip leaves the channel open indefinitely at high limits.
- **DCC / FX threshold probing:** Attackers split amounts just under issuer alert or velocity thresholds across multiple foreign MIDs.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Issuer Bank | Disable international, online (CNP), and contactless usage by default at issuance and let cardholders toggle channels and set custom spend limits in real time <a href="#ref-1">[1]</a>. |
| Regulatory | Issuer Bank | Implement risk-based authentication mechanisms and validation checks for non-recurring cross-border CNP transactions (compliance date Oct 1, 2026) <a href="#ref-2">[2]</a>. |
| Regulatory | Issuer Bank | Retain responsibility for secure authentication architectures and customer compensation where non-compliance or systemic security gaps cause loss <a href="#ref-2">[2]</a>. |
| Atlas guidance | Issuer Bank | Combine country/MCC velocity with travel-history heuristics, step up non-3DS foreign charges above risk thresholds, and auto-prompt cardholders to disable international CNP after inactivity windows. |

## Watch-outs and validation

- **Legitimate lookalikes:** SaaS subscriptions, cloud billing, airline/hotel bookings, and genuine overseas travel where a customer has not notified the bank.
- **Signals needed:** International channel enablement timestamp, merchant country/MCC, 3DS authentication indicator (ECI), and prior foreign spend baseline.
- **Staging validation:** Test international non-3DS auth requests with the international toggle off (expect immediate decline) and with high-risk country + velocity bursts (expect step-up or hold).

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction – Credit Card and Debit Card – Issuance and Conduct Directions, 2022</em>, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12300">RBI Master Direction 12300</a>. Applies to scheduled commercial banks and authorised NBFC card issuers.</li>
  <li id="ref-2">Reserve Bank of India, <em>Authentication Mechanisms for Digital Payment Transactions Directions, 2025</em>, <code>RBI/2025-26/79</code> (Sep 25, 2025), <a href="https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&Mode=0">RBI Notification 12898</a>. Domestic deadline Apr 1, 2026; cross-border non-recurring CNP risk-based auth deadline Oct 1, 2026.</li>
</ol>
