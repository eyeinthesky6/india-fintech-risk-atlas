---
title: Shell Merchant Onboarding & CDD Failures
description: PA-001 — Dummy websites, incomplete KYB/CDD, Contact Point Verification gaps, and impersonated merchant entities.
recordId: PA-001
products:
  - payment-aggregator
recordType: fraud-pattern
theme: monitoring-mules-merchants
lifecycle:
  - onboarding
  - monitoring
actors:
  - payment-aggregator
  - merchant
  - acquirer-bank
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Shell merchant onboarding happens when bad actors register a seemingly legitimate storefront or services firm with a Payment Aggregator (PA) to obtain live checkout APIs or payment links. They pass weak KYC checks using rented/stolen documents, template websites, or bypassed Contact Point Verification (CPV), then funnel proceeds from phishing, fake investments, or prohibited activities through the merchant ID (MID).

## Impact

- **PAs & Sponsor Banks:** Regulatory penalties, enforcement actions on onboarding freezes, reputational damage, and unrecovered chargeback liabilities after the shell disappears.
- **Customers:** Direct loss to scam storefronts displaying trusted bank/PA checkout seals.

## Common patterns

- **Template storefront swap:** Merchant presents a clean e-commerce template during underwriting (with dummy products and copied policies), then swaps content or redirects payment links after approval.
- **Rented / nominee directors:** Freshly incorporated private limited companies or sole proprietorships with zero digital footprint and shared registered addresses/phone numbers.
- **Missing or spoofed CPV:** Onboarding skips physical/video Contact Point Verification for higher-risk tiers or accepts static photographs without geo-tag verification.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Payment Aggregator | Complete Customer Due Diligence (CDD), PAN/CKYCR verification, and background checks before activating live collection and settlement <a href="#ref-1">[1]</a>. |
| Regulatory | Payment Aggregator | Verify that the merchant's website/app accurately reflects the declared business, pricing, refund, and privacy policies, and prohibits banned/illegal goods <a href="#ref-1">[1]</a>. |
| Atlas guidance | Payment Aggregator | Perform automated domain-age checks, graph-link new applicants by bank account/phone/address/IP, and re-crawl active checkout domains periodically after go-live. |
| Atlas guidance | Payment Aggregator | Place newly onboarded MIDs under initial velocity caps and delayed settlement reserves until genuine transaction history builds. |

## Watch-outs and validation

- **Legitimate lookalikes:** Early-stage startups with fresh domains, D2C brands launching via Shopify/WooCommerce templates, and shared coworking-space addresses.
- **Signals needed:** Domain WHOIS age, beneficial-owner graph links, CPV geo-tag timestamp, initial ticket-size distribution, and post-approval website diff scores.
- **Staging validation:** Test onboarding with a mismatched MCC/website description and duplicate director phone/bank account; verify escalation to manual underwriting before live keys issue.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction on Regulation of Payment Aggregators</em>, <code>RBI/DPSS/2025-26/141</code> (Sep 15, 2025), <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896">RBI Master Direction 12896 (Updated Nov 11, 2026)</a>. Applies to authorised bank and non-bank PAs.</li>
</ol>
