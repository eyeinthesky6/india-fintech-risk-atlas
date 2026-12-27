---
title: Inactive Card Activation & Closure TAT Failures
description: CARD-007 — Unsolicited card issuance, auto-activation risk, OTP-free billing charges, and closure delays.
recordId: CARD-007
products:
  - cards
recordType: operational-failure
theme: reconciliation-disputes-protection
lifecycle:
  - onboarding
  - servicing
  - dispute
actors:
  - cardholder
  - issuer-bank
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

RBI strictly governs unsolicited credit card issuance, silent activation of inactive cards, and delayed card closures. Operational failures happen when issuers activate a card without explicit OTP-based customer consent, continue levying annual/joining fees on unactivated cards, report non-activated cards to credit bureaus, or delay closure requests beyond the prescribed turnaround time (TAT).

## Impact

- **Customer:** Unexpected fee bills, damaged credit bureau scores from unrequested cards, and ongoing fraud exposure on unmonitored active plastic.
- **Issuer Banks:** Statutory per-day delay penalties, Ombudsman escalations, reputational damage, and regulatory enforcement actions.

## Common patterns

- **Silent activation:** Card issued as part of a bundled account/loan offer is activated without affirmative OTP consent within 30 days of issuance.
- **Fee accrual on unactivated card:** Annual fee posts to an unused account and compounds into late fees and adverse bureau reporting.
- **Closure friction & TAT breach:** Customer requests closure via email/app, but issuer forces retainment calls or misses the 7-working-day closure window without issuing a closure confirmation.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Issuer Bank | Do not issue unsolicited credit cards or activate a card without explicit OTP-based customer consent; close unactivated cards within 7 working days of seeking confirmation if no consent is given <a href="#ref-1">[1]</a>. |
| Regulatory | Issuer Bank | Honour customer card-closure requests within 7 working days (subject to payment of all dues) and notify the customer immediately upon closure; avoid punitive barriers <a href="#ref-1">[1]</a>. |
| Regulatory | Issuer Bank | Provide accurate billing statements and transparent dispute resolution before reporting contested dues to credit bureaus <a href="#ref-1">[1]</a>. |
| Atlas guidance | Issuer Bank | Automate 30-day consent-expiry sweeps, suppress annual-fee billing and bureau reporting prior to verified activation, and track closure SLAs with automated day-5 escalation alerts. |

## Watch-outs and validation

- **Legitimate lookalikes:** Replacement cards for lost/damaged active cards, and active cards where a customer disputes a legitimate fee without closing the card.
- **Signals needed:** Issuance date, OTP activation consent timestamp/reference, billing-cycle fee flag, closure request ticket ID, and bureau-reporting hold flag.
- **Staging validation:** Simulate an unactivated card crossing 30 days without OTP consent and confirm automatic deactivation, zero fee posting, and no adverse bureau feed record.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction – Credit Card and Debit Card – Issuance and Conduct Directions, 2022</em>, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12300">RBI Master Direction 12300</a>. Applies to scheduled commercial banks and authorised NBFC card issuers.</li>
</ol>
