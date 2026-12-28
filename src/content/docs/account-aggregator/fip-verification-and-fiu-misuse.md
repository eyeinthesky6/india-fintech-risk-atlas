---
title: FIP Consent Verification & Digital Signature Integrity
description: AA-003 - Validating consent artefacts at the FIP, mutual authentication, digitally signed responses, and FIU misuse risks.
recordId: AA-003
products:
  - account-aggregator
recordType: operational-failure
theme: identity-auth
lifecycle:
  - authentication
  - authorization
  - processing
actors:
  - fip
  - fiu
  - account-aggregator
  - bank
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

In a federated consent network, **Financial Information Providers (FIPs)** are the final gatekeepers of customer data. When an AA presents a consent artefact to an FIP, the FIP cannot blindly trust the caller: it must independently verify the consent artefact's validity, mutual authentication, and digital signatures before releasing **digitally signed financial information** back through the secure channel.

Weak verification at the FIP creates a high-severity vulnerability where forged, expired, or revoked consent artefacts could still extract live bank statements or investment holdings.

## Impact

- **FIPs (Banks/Depositories):** Bear direct liability for unauthorised disclosure of customer financial records if they serve stale, tampered, or revoked consent fetches.
- **FIUs:** Risk making credit or underwriting decisions on tampered or unsigned data if they skip verifying FIP digital signatures.
- **Customers:** Lose control over data sharing if revocation at the AA is not honoured synchronously by every connected FIP.

## Common patterns

- **Skipped signature verification:** Accepting consent JSON payloads without cryptographically verifying the AA's digital signature against the trusted registry certificate.
- **Expired or replayed consent pulls:** Failing to reject consent artefacts whose validity window has elapsed or whose one-time nonce was already redeemed.
- **Unsigned/stale FIP responses:** Returning cached or unsigned statements that break downstream FIU tamper detection.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | FIP | Verify the validity and digital signatures of every consent artefact presented by an Account Aggregator before releasing any financial data <a href="#ref-1">[1]</a>. |
| Regulatory | FIP | Implement interfaces that mutually authenticate with the Account Aggregator and transmit digitally signed financial information securely <a href="#ref-1">[1]</a>. |
| Regulatory | FIP / FIU / AA | Adhere to standardised ReBIT API specifications for authentication, signing, and payload transport <a href="#ref-1">[1]</a>. |
| Atlas guidance | FIP / FIU | Maintain automated certificate rotation monitoring, enforce strict clock-skew/expiry rejection on consent timestamps, and reject any one-time consent replay using an idempotent consent-consumption ledger. |

## Watch-outs and validation

- **Legitimate lookalikes:** Retry calls for legitimate asynchronous FIP fetches after a network timeout, which must reference the original session ID without bypassing one-time consent semantics.
- **Signals needed:** Signature verification pass/fail rate, certificate expiry countdown, rejected replay/expired consent counts, and FIP-to-AA mutual TLS status.
- **Staging validation:** Submit a tampered consent artefact (altered date range), an expired consent, and a replayed one-time consent to the FIP staging endpoint; confirm HTTP 4xx rejection and zero data release in all three cases.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction - Non-Banking Financial Company - Account Aggregator (Reserve Bank) Directions, 2016</em>, <code>RBI/DNBR/2016-17/46</code> (Sep 2, 2016; updated Sep 6, 2024), §§7.1–7.3, 9, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10598">RBI Master Direction 10598</a>.</li>
</ol>
