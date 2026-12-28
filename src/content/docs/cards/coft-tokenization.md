---
title: Card-on-File Tokenisation (CoFT) & Cryptogram Validation
description: CARD-001 — CoFT token lifecycle failures, cryptogram mismatches, and plain PAN storage risk.
recordId: CARD-001
products:
  - cards
recordType: operational-failure
theme: identity-auth
lifecycle:
  - initiation
  - authentication
  - authorization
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

Card-on-File Tokenisation (CoFT) replaces a stored 16-digit Primary Account Number (PAN) with a merchant- and device/domain-scoped token issued by a card network or authorized issuer. During checkout, the Payment Aggregator (PA) or merchant sends the token plus a one-time transaction **cryptogram** (TAVV) to the issuer via the card network for validation.

Operational and security failures arise when merchants still cache raw PAN/CVV fields, submit expired or mismatched cryptograms, fail to handle token suspension/deletion events, or cross-use a token generated for one merchant domain on another.

## Impact

- **Customer:** Increased exposure to bulk PAN compromise if raw card data leaks, or failed recurring/checkout payments when tokens fall out of sync with issuer state.
- **Merchants & PAs:** Elevated decline rates on tokenised transactions, regulatory non-compliance penalties for prohibited PAN storage, and PCI-DSS audit findings.
- **Issuer Banks & Networks:** Higher support volumes for stuck token updates, declined standing instructions, and fallback retries that degrade authorisation rates.

## Common patterns

- **Legacy PAN/CVV retention:** A merchant or sub-merchant logs raw PANs in application logs, support tickets, or checkout retry tables despite using CoFT on the primary path.
- **Cryptogram expiry or reuse:** Delayed auth submission or faulty retry logic submits an expired or previously used cryptogram, triggering hard declines from the issuer.
- **Unprocessed token lifecycle events:** Card replacement, closure, or customer-initiated token deletion is not propagated to the merchant's stored-token vault, causing repeated declined debits.
- **Domain-binding mismatch:** Multi-brand merchants reuse a token requested for one MCC or domain under a different storefront ID.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Merchant / Payment Aggregator | Never store plain PAN or CVV after a card transaction; retain only the last four digits and issuer name for reference and use CoFT tokens for stored-card flows <a href="#ref-1">[1]</a>. |
| Regulatory | Issuer Bank / Card Network | Provide customers a clear option to view, manage, and revoke active CoFT tokens across merchants <a href="#ref-1">[1]</a>. |
| Regulatory | Issuer Bank / PSP | Pair non-card-present tokenised checkouts with two distinct authentication factors where required, including at least one dynamic factor <a href="#ref-2">[2]</a>. |
| Atlas guidance | Payment Aggregator | Validate token domain/merchant binding before auth, alert on spikes in cryptogram-validation declines per BIN/network, and run automated PAN-scanning on checkout logs and support exports. |

## Watch-outs and validation

- **Legitimate lookalikes:** Guest checkouts where a customer types card details fresh (no token stored), issuer-side card-renewal re-tokenisation spikes, and low-value contactless/AFA-exempt flows.
- **Signals needed:** Token status webhooks (active/suspended/deleted), cryptogram expiry timestamps, network decline response codes, and merchant-domain IDs.
- **Staging validation:** Simulate an expired cryptogram, a suspended token, and a cross-merchant token replay in network sandbox; confirm hard decline and clean customer-facing re-entry prompt without logging PAN fields.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Tokenisation – Card Transactions: Permitting Card-on-File Tokenisation (CoFT) Services</em>, <code>CO.DPSS.POLC.No.S-516/02-14-003/2021-22</code> (2021), <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12159&Mode=0">RBI Notification 12159</a>. Applies to payment system participants and merchants in India.</li>
  <li id="ref-2">Reserve Bank of India, <em>Authentication Mechanisms for Digital Payment Transactions Directions, 2025</em>, <code>RBI/2025-26/79</code> (Sep 25, 2025), <a href="https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&Mode=0">RBI Notification 12898</a>. Compliance deadline Apr 1, 2026 for domestic transactions.</li>
</ol>
