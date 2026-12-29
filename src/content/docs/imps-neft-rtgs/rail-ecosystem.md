---
title: IMPS, NEFT & RTGS Architecture & Risk Boundaries
description: RAIL-OVERVIEW - Core bank transfer rails, clearing cycles, digital payment security controls, and failed-transaction rules.
recordId: RAIL-OVERVIEW
products:
  - imps-neft-rtgs
recordType: explainer
theme: overview
lifecycle:
  - initiation
  - authentication
  - processing
  - settlement
actors:
  - remitter-bank
  - beneficiary-bank
  - commercial-bank
  - npci
  - payer
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-29"
---

## What it is

India's account-to-account bank transfer backbone runs across three core rails:
- **IMPS (Immediate Payment Service):** Instant 24×7 retail interbank transfer operated by NPCI, typically used via mobile banking, internet banking, and API payouts.
- **NEFT (National Electronic Funds Transfer):** 24×7 half-hourly batch settlement rail operated by RBI for retail and corporate transfers with no statutory minimum or maximum amount.
- **RTGS (Real Time Gross Settlement):** 24×7 real-time, gross-settled rail operated by RBI designed for high-value, time-critical interbank and corporate transfers.

Across all three rails, participating commercial banks must apply RBI's **Digital Payment Security Controls** (covering internet banking, mobile banking, general security governance, and multi-factor authentication) alongside RBI's **TAT Harmonisation** rules for failed transfers.

## Impact

- **Remitters & Corporates:** Rely on IMPS/NEFT/RTGS for payroll, vendor payouts, treasury sweeps, and high-value asset settlements where irreversible misdirected credits are costly.
- **Remitter & Beneficiary Banks:** Bear fraud, account-takeover, session-security, and SLA-penalty exposure across internet, mobile, and branch channels.
- **Ecosystem:** Depends on accurate IFSC/account validation, timely beneficiary credit/reversal handling, and strong authentication before irreversible funds leave.

## Common patterns

- **Rail-boundary blind spots:** Applying strict retail fraud limits on UPI while leaving IMPS/NEFT/RTGS API or internet-banking beneficiary transfers under-monitored.
- **Irreversible push-payment finality:** High-value transfers initiated via compromised internet banking sessions moving through RTGS/NEFT before anomaly checks fire.
- **Inconsistent failed-credit recovery:** Treating IMPS timeouts differently from NEFT/RTGS return messages in back-office reconciliation.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Commercial Bank | Maintain Board-approved digital payment security governance, general security controls, and robust multi-factor authentication across internet and mobile banking channels <a href="#ref-1">[1]</a>. |
| Regulatory | Commercial Bank / PSP | Design and apply appropriate additional factor authentication mechanisms based on transaction risk and regulatory exemptions <a href="#ref-2">[2]</a>. |
| Regulatory | Remitter / Beneficiary Bank | Reverse failed IMPS transfers unable to credit the beneficiary account latest by T+1 day, paying ₹100/day compensation beyond T+1 <a href="#ref-3">[3]</a>. |
| Atlas guidance | Remitter Bank | Apply unified customer-level outbound velocity and anomaly scoring across **all** rails combined (UPI + IMPS + NEFT + RTGS) rather than siloed per-rail limits. |

## Watch-outs and validation

- **Legitimate lookalikes:** Scheduled corporate payroll batches, tax remittances, and end-of-quarter treasury sweeps producing planned RTGS/NEFT volume spikes.
- **Signals needed:** Rail type (`IMPS`/`NEFT`/`RTGS`), channel (mobile/web/branch/API), beneficiary age, amount vs. 90-day baseline, MFA outcome, and UTR/RRN status.
- **Staging validation:** Confirm cross-rail velocity counters increment consistently when consecutive test transfers are sent over IMPS, NEFT, and RTGS from the same customer account.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Digital Payment Security Controls Directions, 2026</em>, <code>RBI/DoS/2026-27/411</code>, Ch. II–V §§25, 29, 42, <a href="https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13642">RBI Master Direction 13642</a>.</li>
  <li id="ref-2">Reserve Bank of India, <em>Authentication Mechanisms for Digital Payment Transactions Directions, 2025</em>, <code>RBI/2025-26/79</code>, <a href="https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&amp;Mode=0">RBI Notification 12898</a>.</li>
  <li id="ref-3">Reserve Bank of India, <em>Harmonisation of Turn Around Time (TAT) and customer compensation for failed transactions</em>, <code>RBI/2019-20/67</code> (Sep 20, 2019), Annex (IMPS), <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&amp;Mode=0">RBI Notification 11693</a>. <strong>Superseded (Dec 24, 2026):</strong> consolidated into RBI <em>Digital Payments - Customer Protection Directions, 2026</em>, <code>RBI/DPSS/2026-27/484</code>, §4 / Table 1, <a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&amp;Mode=0">RBI Notification 13807</a>.</li>
</ol>
