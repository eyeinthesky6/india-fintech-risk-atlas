---
title: IMPS, NEFT & RTGS Failed-Transaction TAT & Reconciliation
description: RAIL-003 - T+1 auto-reversal timelines for IMPS, ₹100/day penalty calculation, UTR tracking, and stuck-credit recovery.
recordId: RAIL-003
products:
  - imps-neft-rtgs
recordType: recovery-process
theme: reconciliation-disputes-protection
lifecycle:
  - reconciliation
  - dispute
  - recovery
  - servicing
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

When an IMPS, NEFT, or RTGS transfer debits the remitter's account but fails to credit the beneficiary (due to closed/frozen accounts, invalid IFSC, switch timeouts, or network drops), funds sit in suspense/clearing accounts until reversed or returned.

Under RBI's **TAT Harmonisation** circular, for **IMPS**, if the beneficiary bank is unable to credit the beneficiary account, it must perform **auto-reversal latest on T+1 day**—failing which the bank must pay **₹100 per day of delay beyond T+1** to the customer automatically.

## Impact

- **Customers & Businesses:** Experience temporary liquidity locks during payroll, vendor, or EMI transfers and confusion when bank apps show "debited" without a clear UTR/RRN outcome.
- **Banks:** Pay automatic ₹100/day per-item compensation penalties, absorb Ombudsman escalations, and accumulate aged suspense-ledger breaks when clearing reconciliation lags.
- **Reconciliation Teams:** Face elevated manual exception queues during end-of-day cutovers and bank holidays.

## Common patterns

- **Silent IMPS timeout:** Switch returns a `deemed approved` or timeout code (`91`/`U30` style); remitter bank debits customer while beneficiary bank fails to post or auto-reverse within T+1.
- **Unmatched return UTRs:** Beneficiary bank returns an NEFT/RTGS credit with a new return reference number that fails automatic linking to the original customer debit.
- **Suppressed delay compensation:** Reversing principal after T+3 or T+4 without crediting the mandatory ₹100/day compensation until the customer complains.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Beneficiary Bank | Where an IMPS transaction cannot be credited to the beneficiary account, auto-reverse it latest on **T+1 day** <a href="#ref-1">[1]</a>. |
| Regulatory | Bank (IMPS) | Pay **₹100 per day** of delay beyond T+1 day automatically to the customer's account without waiting for a complaint <a href="#ref-1">[1]</a>. |
| Atlas guidance | Remitter / Beneficiary Bank | Reconcile IMPS RRN and NEFT/RTGS UTR switch files automatically every clearing cycle, age every uncredited debit against a T+1 SLA clock, and auto-post delay compensation alongside principal reversals. |

## Watch-outs and validation

- **Legitimate lookalikes:** Scheduled NEFT batch transitions crossing midnight or valid recipient accounts where credit succeeded but the recipient's SMS alert was delayed.
- **Signals needed:** Debit timestamp (`T`), rail (`IMPS`/`NEFT`/`RTGS`), UTR/RRN, clearing return reason code, reversal posting timestamp, and calculated delay penalty.
- **Staging validation:** Replay a synthetic IMPS transfer that fails beneficiary credit and verify the reconciliation engine flags it at T+12h, auto-reverses before T+1, and computes ₹100/day accurately when simulated past T+1.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Harmonisation of Turn Around Time (TAT) and customer compensation for failed transactions</em>, <code>RBI/2019-20/67</code> (Sep 20, 2019), Annex (Immediate Payment System - IMPS), <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&amp;Mode=0">RBI Notification 11693</a>. <strong>Superseded (Dec 24, 2026):</strong> consolidated into RBI <em>Digital Payments - Customer Protection Directions, 2026</em>, <code>RBI/DPSS/2026-27/484</code>, §4 / Table 1, <a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&amp;Mode=0">RBI Notification 13807</a>.</li>
</ol>
