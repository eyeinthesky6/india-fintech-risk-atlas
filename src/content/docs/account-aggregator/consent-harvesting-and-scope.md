---
title: Consent Harvesting, Scope Creep & Revocation Failures
description: AA-001 - Over-broad consent artefacts, missing attributes, dark-pattern UX, and broken partial/full consent revocation.
recordId: AA-001
products:
  - account-aggregator
recordType: fraud-pattern
theme: social-engineering
lifecycle:
  - initiation
  - authentication
  - servicing
actors:
  - account-aggregator
  - fiu
  - bank
  - borrower
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

In the Account Aggregator flow, the **consent artefact** is the single enforceable contract defining what financial information is fetched, from which accounts, for what purpose, how often, and for how long. Fraudulent or aggressive FIUs attempt to abuse this layer through dark-pattern consent screens: bundling unrelated accounts, requesting multi-year recurring fetches for a one-time loan underwriting check, or obscuring the customer's right to revoke consent.

Under RBI's Directions, the AA must present every mandatory attribute of the consent artefact clearly before approval, provide a working revocation mechanism (including partial revocation), and ensure every electronic consent artefact is logged, audited, and verifiable.

## Impact

- **Customers:** Unknowingly expose multi-year bank statement histories or recurring balance snapshots long after a single service request ends.
- **NBFC-AAs:** Face regulatory censure and loss of user trust if consent UX obscures scope or revocation fails to stop downstream FIP pulls.
- **FIUs:** Risk audit failures and legal liability under RBI Directions and data-protection rules for fetching beyond stated purpose.

## Common patterns

- **Duration/frequency inflation:** Requesting a 3-year periodic fetch when a one-time 6-month snapshot suffices for credit evaluation.
- **Buried revocation controls:** Making consent approval a single tap while hiding revocation deep inside account settings.
- **Silent recurring fetches:** Failing to trigger notification callbacks to the customer URL whenever a consent artefact is exercised.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Account Aggregator | Obtain consent via a standardised consent artefact containing all mandatory attributes (including the notification URL for every access event) and disclose the customer's right to complain <a href="#ref-1">[1]</a>. |
| Regulatory | Account Aggregator | Provide customers a working functionality to revoke consent, including partial revocation for specific accounts or data ranges <a href="#ref-1">[1]</a>. |
| Regulatory | Account Aggregator | Ensure every electronic consent artefact is capable of being logged, audited, and verified, and enable customers to inspect their history of consents and FIUs <a href="#ref-1">[1]</a>. |
| Atlas guidance | FIU / Account Aggregator | Enforce purpose-bound preset templates (e.g. "one-time 6-month underwriting fetch") and block recurring consent pulls immediately upon revocation with a confirmed timestamp receipt. |

## Watch-outs and validation

- **Legitimate lookalikes:** Ongoing wealth management or cash-flow monitoring services that legitimately require periodic fetches with explicit customer opt-in and clear renewal dates.
- **Signals needed:** Consent fetch mode (one-time vs. periodic), date range window, frequency, data-life expiry, notification callback delivery status, and revocation propagation latency.
- **Staging validation:** Create a periodic consent artefact, revoke one of two linked accounts (partial revocation), and verify subsequent FIP fetch requests succeed only for the remaining active account.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction - Non-Banking Financial Company - Account Aggregator (Reserve Bank) Directions, 2016</em>, <code>RBI/DNBR/2016-17/46</code> (Sep 2, 2016; updated Sep 6, 2024), §§6.2–6.7, 10, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10598">RBI Master Direction 10598</a>.</li>
</ol>
