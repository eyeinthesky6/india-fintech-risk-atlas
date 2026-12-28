---
title: Cross-Border Payment Aggregator (PA-CB) Invoicing & FEMA Controls
description: PA-004 — Import/export collection account separation, invoice-matching failures, transaction-limit breaches, and prohibited FX flows.
recordId: PA-004
products:
  - payment-aggregator
recordType: preventive-control
theme: policy
lifecycle:
  - onboarding
  - processing
  - settlement
  - reconciliation
actors:
  - payment-aggregator
  - merchant
  - acquirer-bank
  - issuer-bank
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Cross-Border Payment Aggregators (PA-CB) facilitate online cross-border payments for permitted **import** and **export** of goods and services under RBI's PA framework and FEMA rules. Risks arise when import and export fund flows are commingled, invoice/purpose-code documents are missing or fabricated, per-transaction limits are breached via split payments, or non-permissible categories (such as unapproved capital-account transfers or prohibited goods) slip through.

## Impact

- **PA-CB & AD Category-I Bank:** FEMA/regulatory breaches, suspension of cross-border authorisation, frozen settlement corridors, and heavy audit remediation costs.
- **Merchants & Customers:** Blocked customs/e-FIRA clearances, delayed cross-border settlements, and FX reversal losses.

## Common patterns

- **Split-invoice limit evasion:** High-value order broken into multiple smaller invoices to stay under per-transaction regulatory thresholds or avoid enhanced due diligence.
- **Missing or recycled invoices:** Generic PDF invoices reused across unrelated payouts or mismatched between payer name, currency, and shipped goods/services.
- **Import/Export account commingling:** Routing export receivables through the Import Collection Account (or vice versa) instead of maintaining segregated designated accounts.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | PA-CB | Maintain strictly segregated Import Collection Accounts and Export Collection Accounts with Authorised Dealer (AD) Category-I banks and comply with FEMA/purpose-code rules <a href="#ref-1">[1]</a>. |
| Regulatory | PA-CB | Conduct enhanced CDD on merchants, obtain valid invoices/shipping/service proofs, and enforce prohibited-goods and per-transaction limits <a href="#ref-1">[1]</a>. |
| Atlas guidance | PA-CB | Hash and deduplicate uploaded invoice PDFs, cross-check payer/beneficiary countries and sanctions lists automatically, and flag split-order patterns across short time windows. |

## Watch-outs and validation

- **Legitimate lookalikes:** Milestone-based SaaS/consulting export invoices paid in tranches, and repeat B2B orders with similar line items from the same overseas client.
- **Signals needed:** Purpose code, invoice number/hash, shipment/service proof, AD bank reference, currency, and beneficiary country code.
- **Staging validation:** Test uploading a duplicate invoice hash and attempting an export settlement through an import account route; confirm immediate rejection.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction on Regulation of Payment Aggregators</em>, <code>RBI/DPSS/2025-26/141</code> (Sep 15, 2025), <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896">RBI Master Direction 12896 (Updated Nov 11, 2026)</a>. Incorporates PA-CB framework requirements for cross-border PAs.</li>
</ol>
