---
title: Account Aggregator (NBFC-AA) Architecture
description: AA-OVERVIEW - Consent-manager role, FIP/AA/FIU boundaries, ReBIT API standardisation, and Scale-Based Regulation placement.
recordId: AA-OVERVIEW
products:
  - account-aggregator
recordType: explainer
theme: overview
lifecycle:
  - onboarding
  - authentication
  - processing
  - servicing
actors:
  - account-aggregator
  - fip
  - fiu
  - bank
  - regulated-entity
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

An **Account Aggregator (NBFC-AA)** is an RBI-regulated consent manager that retrieves, consolidates, and presents a customer's financial information from **Financial Information Providers (FIPs)** (banks, NBFCs, depositories, insurers, pension funds) to **Financial Information Users (FIUs)** (lenders, wealth advisors, insurers) strictly on the basis of an explicit, standardised **consent artefact**.

Crucially, an NBFC-AA is blind to the underlying data: FIPs digitally sign and encrypt financial records before sending them through the AA, and the AA is prohibited from supporting financial transactions. Under RBI's Technical Specification framework, all ecosystem participants must follow API standards published by **Reserve Bank Information Technology Private Limited (ReBIT)**.

## Impact

- **Customers:** Gain granular, revocable, machine-readable control over financial data sharing instead of handing over internet banking passwords or unverified PDFs.
- **NBFC-AAs:** Operate under strict data-blindness, security, and non-transactional boundaries; violations trigger direct supervisory action.
- **FIPs & FIUs:** Bear legal responsibility for verifying consent artefacts, encrypting payloads, and enforcing stated purpose limits.

## Common patterns

- **Screen-scraping shadow flows:** Asking users for banking credentials instead of routing through regulated AA/ReBIT APIs.
- **Role-boundary drift:** Treating an AA like a data broker, credit bureau, or payment initiator.
- **Unilateral API drift:** Implementing custom payload fields outside ReBIT's published API specification, breaking interoperability and auditability.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Account Aggregator | Provide services strictly on the customer's explicit consent backed by appropriate agreements and proper customer identification; never support transactions <a href="#ref-1">[1]</a>. |
| Regulatory | Account Aggregator / FIP / FIU | Comply with standardised API technical specifications published by ReBIT for all ecosystem data exchanges <a href="#ref-1">[1]</a>. |
| Regulatory | Account Aggregator | Maintain a Board-approved customer grievance redressal policy and integrate with the Reserve Bank - Integrated Ombudsman Scheme, 2021 <a href="#ref-1">[1]</a>. |
| Atlas guidance | FIP / FIU | Log every consent handle, ReBIT API schema version, and participant digital signature to maintain an immutable end-to-end audit trail for disputes. |

## Watch-outs and validation

- **Legitimate lookalikes:** Direct customer-facing Personal Financial Management (PFM) dashboards that ingest data via an authorised AA consent artefact without storing banking credentials.
- **Signals needed:** Consent artefact ID, FIP/FIU entity IDs, ReBIT schema version, digital signature validation outcome, and revocation status.
- **Staging validation:** Validate end-to-end consent creation, signed FIP fetch, FIU decryption, and revocation against ReBIT sandbox schemas before onboarding live institutions.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction - Non-Banking Financial Company - Account Aggregator (Reserve Bank) Directions, 2016</em>, <code>RBI/DNBR/2016-17/46</code> (Sep 2, 2016; updated Sep 6, 2024), §§5, 9, 11, 12, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10598">RBI Master Direction 10598</a>.</li>
</ol>
