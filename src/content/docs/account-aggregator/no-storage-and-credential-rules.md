---
title: AA Data Blindness, Credential Prohibition & IT Security
description: AA-002 - Preventing credential storage, plaintext exposure, unauthorised data access, and non-compliant use of customer data.
recordId: AA-002
products:
  - account-aggregator
recordType: preventive-control
theme: identity-auth
lifecycle:
  - authentication
  - processing
  - monitoring
actors:
  - account-aggregator
  - fip
  - fiu
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

The Account Aggregator security model assumes the AA is a **pass-through, blind conduit**: it coordinates authentication and consent but must never request or store customer credentials (passwords, PINs, private keys) used to access accounts at FIPs, nor use or access customer financial information for any purpose outside account aggregation.

If an AA or its technology vendor violates this boundary (for example, by logging decrypted payloads in APM traces, caching private keys, or reusing customer metadata for marketing/cross-sell), a single breach exposes raw financial histories across multiple banks simultaneously.

## Impact

- **Customers:** Face catastrophic multi-bank privacy exposure if credentials or decrypted statements leak through an intermediary.
- **NBFC-AAs:** Face systemic breach liability, immediate supervisory intervention, and revocation of Certificate of Registration.
- **FIPs:** Must protect customer accounts against credential theft and unauthorised automated scraping disguised as aggregation.

## Common patterns

- **Credential-capture fallback:** Prompting users for net-banking passwords when an FIP API experiences temporary downtime.
- **Debug/observability leakage:** Accidentally writing encrypted payloads, OTPs, or session keys into application logs or third-party analytics SDKs.
- **Secondary data monetisation:** Mining consent metadata (which lenders a user applied to, or how often they check balances) for ads or profiling.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Account Aggregator | Never request or store customer credentials (passwords, PINs, private keys) used for authenticating with FIPs <a href="#ref-1">[1]</a>. |
| Regulatory | Account Aggregator | Adopt IT security safeguards protecting systems against unauthorised access, alteration, destruction, disclosure, or dissemination of records <a href="#ref-1">[1]</a>. |
| Regulatory | Account Aggregator | Do not use or access any customer information other than for performing the regulated business of account aggregation <a href="#ref-1">[1]</a>. |
| Atlas guidance | Account Aggregator | Use automated log-scrubbing/DLP rules on edge gateways and microservices, isolate cryptographic key material in HSMs, and run periodic red-team checks verifying zero credential or payload persistence. |

## Watch-outs and validation

- **Legitimate lookalikes:** Ephemeral encrypted transit buffers required to stream FIP payloads asynchronously to FIUs before immediate purge.
- **Signals needed:** HSM key-usage logs, API gateway DLP alerts, database schema scans for prohibited credential/payload columns, and outbound egress allowlists.
- **Staging validation:** Inject synthetic canary account numbers and dummy passwords in staging test flows, then grep logs, caches, databases, and telemetry exports to confirm zero persistence.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction - Non-Banking Financial Company - Account Aggregator (Reserve Bank) Directions, 2016</em>, <code>RBI/DNBR/2016-17/46</code> (Sep 2, 2016; updated Sep 6, 2024), §§8, 10, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10598">RBI Master Direction 10598</a>.</li>
</ol>
