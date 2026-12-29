---
title: PPI Failed Transactions, TAT Reversals & Grievance Redressal
description: PPI-003 - Auto-reversal timelines, ₹100/day compensation rules, login separation, and expiry/disclosure obligations for wallets.
recordId: PPI-003
products:
  - wallets-ppi
recordType: recovery-process
theme: reconciliation-disputes-protection
lifecycle:
  - reconciliation
  - dispute
  - recovery
  - servicing
actors:
  - ppi-issuer
  - payer
  - merchant
  - bank
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-29"
---

## What it is

When a PPI wallet or prepaid card transaction fails mid-flight (for example, the wallet is debited but the merchant never receives confirmation, or a remitter's bank account is debited without crediting the beneficiary PPI), funds can get stuck between the issuer, switch, and merchant acquirer.

RBI's TAT harmonisation framework binds both PPI issuers and partner rails to fixed auto-reversal windows and mandatory ₹100/day delay compensation. Separately, the PPI Master Direction mandates clear fee/expiry disclosures, a formal publicly disclosed grievance redressal mechanism, and login separation if a wallet shares an app with other services.

## Impact

- **Customers:** Experience locked working capital during failed bill, transit, or retail payments, and risk losing track of charges or expiry dates without clear disclosures.
- **PPI Issuers:** Incur automatic ₹100/day per-transaction delay penalties plus Ombudsman escalations when auto-reversals stall past T+1 or T+5.
- **Support Operations:** Face high ticket volumes when status screens fail to distinguish pending clearing from completed debits.

## Common patterns

- **Silent merchant timeout:** Wallet debit succeeds on the issuer ledger, merchant checkout times out, and no automated reversal triggers within the prescribed TAT.
- **Uncredited wallet load:** Remitter's bank account is debited for a PPI top-up, but the wallet balance stays unchanged past T+1.
- **Opaque expiry or fee deductions:** Dormant or expiring balances deducted without prior transparent terms in English, Hindi, and regional languages.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | PPI Issuer | Disclose all charges, fees, and expiry terms clearly (preferably in English, Hindi, and the local language) and maintain a publicly disclosed grievance redressal framework with a designated nodal officer <a href="#ref-1">[1]</a>. |
| Regulatory | PPI Issuer | Ensure wallets sharing a login with other services offered by the issuer implement RBI's required separation/security controls <a href="#ref-1">[1]</a>. |
| Regulatory | PPI Issuer / Bank | Reverse uncredited or unconfirmed failed transactions within prescribed timelines: T+1 day for failed PPI load/credit reversals (or applicable UPI/card/IMPS rail TAT where the transaction rides on that rail), with ₹100/day compensation for delays beyond the deadline <a href="#ref-2">[2]</a>. |
| Atlas guidance | PPI Issuer | Track each failed debit with an SLA countdown timer tied to its underlying rail (UPI, IMPS, card, or wallet-to-wallet), and automate pro-active compensation posting alongside the reversal so customers do not need to file a ticket. |

## Watch-outs and validation

- **Legitimate lookalikes:** Successful merchant authorizations awaiting routine settlement capture or intentional customer refunds initiated outside a failed-transaction flow.
- **Signals needed:** Original debit timestamp (`T`), underlying rail type, beneficiary/merchant confirmation state, reversal posting timestamp, and compensation calculation log.
- **Staging validation:** Simulate a failed wallet-to-merchant payment with no confirmation callback and confirm automatic reversal triggers before T+1 expires and logs ₹100/day compensation when aged past the SLA.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction on Prepaid Payment Instruments (PPIs)</em>, <code>RBI/DPSS/2021-22/82</code> (Aug 27, 2021; updated Sep 30, 2026), §§15, 16, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12156">RBI Master Direction 12156</a>.</li>
  <li id="ref-2">Reserve Bank of India, <em>Harmonisation of Turn Around Time (TAT) and customer compensation for failed transactions</em>, <code>RBI/2019-20/67</code> (Sep 20, 2019), Annex (Prepaid Payment Instruments), <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&amp;Mode=0">RBI Notification 11693</a>. <strong>Superseded (Dec 24, 2026):</strong> consolidated into RBI <em>Digital Payments - Customer Protection Directions, 2026</em>, <code>RBI/DPSS/2026-27/484</code>, §4 / Table 1, <a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&amp;Mode=0">RBI Notification 13807</a>.</li>
</ol>
