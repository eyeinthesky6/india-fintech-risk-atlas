---
title: Prepaid Payment Instruments (Wallets & PPIs) Architecture
description: PPI-OVERVIEW - Bank and non-bank wallet issuers, small vs. full-KYC tiers, escrow backing, and interoperability boundaries.
recordId: PPI-OVERVIEW
products:
  - wallets-ppi
recordType: explainer
theme: overview
lifecycle:
  - onboarding
  - processing
  - settlement
  - recovery
actors:
  - ppi-issuer
  - bank
  - payer
  - merchant
  - npci
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-29"
---

## What it is

Prepaid Payment Instruments (PPIs) are wallets and prepaid cards that facilitate the purchase of goods and services, financial services, and funds transfers against the value stored on the instrument. Under RBI's Master Direction on PPIs, both banks and authorised non-bank entities can issue PPIs. Bank-issued PPI balances sit inside the bank's Net Demand and Time Liabilities (NDTL), whereas non-bank PPI issuers must hold outstanding customer float in an escrow account with a scheduled commercial bank.

RBI categorises open-system and semi-closed PPIs primarily into **Small PPIs** (minimum-detail instruments capped at ₹10,000 monthly load and outstanding balance) and **Full-KYC PPIs** (higher-limit instruments supporting ₹2,00,000 outstanding balance, funds transfers, and mandatory interoperability).

## Impact

- **Customers:** Depend on PPI issuers for transparent fee/expiry disclosures, protection of stored value in escrow, and predictable failed-transaction refunds.
- **Non-bank PPI Issuers:** Face strict licensing, escrow, AML/KYC, and interoperability obligations, with a one-year cooling period if authorisation applications are returned.
- **Partner Banks & Ecosystem:** Bear settlement exposure where wallets interoperate over UPI, card networks, or IMPS rails.

## Common patterns

- **Unlicensed stored-value loops:** Launching "wallet" balances or loyalty credits usable across third-party merchants without PPI authorisation.
- **Bank vs. non-bank custody confusion:** Failing to isolate non-bank customer float inside an RBI-compliant escrow account.
- **Tier misclassification:** Granting Full-KYC transfer or interoperability features to minimum-detail Small PPI holders.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | PPI Issuer | Apply KYC/AML safeguards and load/outstanding ceilings strictly matching the issued PPI tier (Small PPI vs. Full-KYC PPI) <a href="#ref-1">[1]</a>. |
| Regulatory | PPI Issuer (Non-bank) | Hold outstanding PPI float in an escrow account with a scheduled commercial bank strictly under RBI deployment rules <a href="#ref-1">[1]</a>. |
| Regulatory | PPI Issuer | Implement a Board-approved Information Security Policy covering authentication, fraud prevention, and risk management <a href="#ref-1">[1]</a>. |
| Regulatory | PPI Issuer | Follow the auto-reversal and compensation timelines of the underlying rail (UPI, card network, IMPS) or PPI wallet rules for failed transactions <a href="#ref-2">[2]</a>. |
| Atlas guidance | PPI Issuer | Maintain separate ledgers per PPI tier (Small, Full-KYC, Gift, Transit) and enforce hard server-side caps before authorising loads or debits. |

## Watch-outs and validation

- **Legitimate lookalikes:** Closed-system merchant vouchers and single-entity gift balances redeemable strictly with the issuer are distinct from interoperable semi-closed PPIs.
- **Signals needed:** KYC tier flag, monthly/annual load counter, current outstanding balance, escrow reconciliation status, and linked rail (UPI/card/IMPS).
- **Staging validation:** Test boundary loads (₹9,999 vs. ₹10,001 on Small PPI; ₹1,99,999 vs. ₹2,00,001 on Full-KYC PPI) and verify escrow invariant matching against simulated settlement batches.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction on Prepaid Payment Instruments (PPIs)</em>, <code>RBI/DPSS/2021-22/82</code> (Aug 27, 2021; updated Sep 30, 2026), §§6, 9, 11, 12, 14, 15, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12156">RBI Master Direction 12156</a>.</li>
  <li id="ref-2">Reserve Bank of India, <em>Harmonisation of Turn Around Time (TAT) and customer compensation for failed transactions</em>, <code>RBI/2019-20/67</code> (Sep 20, 2019), Annex, <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&amp;Mode=0">RBI Notification 11693</a>. <strong>Superseded (Dec 24, 2026):</strong> consolidated into RBI <em>Digital Payments - Customer Protection Directions, 2026</em>, <code>RBI/DPSS/2026-27/484</code>, §4 / Table 1, <a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&amp;Mode=0">RBI Notification 13807</a>.</li>
</ol>
