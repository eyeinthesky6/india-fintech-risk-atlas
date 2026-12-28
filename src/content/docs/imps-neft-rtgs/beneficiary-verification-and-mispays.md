---
title: Beneficiary Verification, Misdirected Credits & Name Mismatches
description: RAIL-001 - Reducing wrong-account transfers, vendor impersonation, and account/IFSC typos across IMPS, NEFT, and RTGS.
recordId: RAIL-001
products:
  - imps-neft-rtgs
recordType: preventive-control
theme: social-engineering
lifecycle:
  - initiation
  - authorization
  - recovery
actors:
  - remitter-bank
  - beneficiary-bank
  - commercial-bank
  - payer
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Unlike UPI—where users immediately see a verified payee name linked to a VPA before entering their PIN—classic bank transfers over IMPS, NEFT, and RTGS historically relied on the remitter manually typing an **account number and IFSC code**. A single digit typo, a spoofed invoice (Business Email Compromise), or a pasted mule account number causes funds to credit an unintended recipient immediately.

Because push payments settle with finality, recovering a misdirected credit depends on beneficiary-bank cooperation rather than unilateral reversal, making **pre-transfer verification** and **beneficiary-addition security** essential controls.

## Impact

- **Customers & Corporates:** Face slow, uncertain recovery of misdirected or BEC-diverted high-value payouts when accounts are emptied immediately after credit.
- **Remitter Banks:** Absorb dispute handling costs, legal notices, and customer dissatisfaction when UI flows omit clear beneficiary confirmation.
- **Beneficiary Banks:** Receive freeze/recall requests and must verify legitimate ownership before debiting or returning disputed credits.

## Common patterns

- **Invoice bank-change fraud (BEC):** Attacker spoofs a known vendor email with an updated account number/IFSC; finance approves an RTGS/NEFT transfer without out-of-band verification.
- **Single-digit typo credits:** Manual copy/entry errors on mobile or branch forms sending funds to an unrelated account in the same branch/IFSC.
- **Beneficiary-name ignoring:** UI allowing the user to save any custom "nickname" while hiding or omitting the CBS-registered account holder name.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Commercial Bank | Enforce robust authentication and session security controls around beneficiary addition and digital payment initiation in internet and mobile banking <a href="#ref-1">[1]</a>. |
| Regulatory | Commercial Bank | Apply multi-factor authentication checks appropriate to payment risk before authorising new payees or high-value outbound transfers <a href="#ref-2">[2]</a>. |
| Atlas guidance | Remitter Bank | Perform a pre-transfer beneficiary name check (where supported on the rail) and display the CBS-registered name prominently alongside the user's nickname, warning loudly on mismatch. |
| Atlas guidance | Remitter Bank / Corporate | Enforce cooling-off windows or tiered transfer caps for newly added beneficiaries, and require dual approval (maker-checker) for corporate vendor bank-account changes. |

## Watch-outs and validation

- **Legitimate lookalikes:** Joint accounts, sole proprietorships using a trade name different from the owner's legal name, or parent-subsidiary corporate accounts.
- **Signals needed:** Registered CBS account holder name, user-entered payee name, edit distance/fuzzy match score, beneficiary creation timestamp, and approval channel.
- **Staging validation:** Trigger a test transfer where the entered name diverges completely from the mock CBS account name and verify the UI surfaces a clear mismatch warning before confirmation.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Digital Payment Security Controls Directions, 2026</em>, <code>RBI/DoS/2026-27/411</code>, Ch. III–V §42, <a href="https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13642">RBI Master Direction 13642</a>.</li>
  <li id="ref-2">Reserve Bank of India, <em>Authentication Mechanisms for Digital Payment Transactions Directions, 2025</em>, <code>RBI/2025-26/79</code>, <a href="https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&amp;Mode=0">RBI Notification 12898</a>.</li>
</ol>
