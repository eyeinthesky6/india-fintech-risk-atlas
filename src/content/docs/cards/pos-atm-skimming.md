---
title: ATM/POS Skimming, Magstripe Fallback & Shimming
description: CARD-004 — Card-present data capture via skimmers, EMV chip shims, and magstripe fallback abuse.
recordId: CARD-004
products:
  - cards
recordType: fraud-pattern
theme: identity-auth
lifecycle:
  - initiation
  - authentication
  - authorization
  - monitoring
actors:
  - cardholder
  - merchant
  - acquirer-bank
  - issuer-bank
  - card-network
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-29"
---

## What it is

Card-present (CP) compromise targets the physical card reader at ATMs and POS terminals. Skimmers capture Track 1/2 magnetic-stripe data while pinhole cameras or fake PIN overlays record the cardholder's PIN. On EMV chip cards, **shimming** inserts an ultra-thin reader inside the chip slot, or attackers force a **magstripe fallback** to replay cloned Track 2 data at terminals or jurisdictions that still accept magstripe auth.

## Impact

- **Customer:** Unauthorised ATM cash withdrawals or POS purchases, often discovered only after multiple consecutive debits.
- **Issuer & Acquirer Banks:** Direct cash-out loss, card reissuance costs, forensic ATM/terminal inspection expenses, and network liability-shift disputes.

## Common patterns

- **Cross-border magstripe cash-out:** Skimmed domestic Track 2 data is cloned onto blank cards and used at foreign ATMs that have not enforced EMV chip checks.
- **Forced fallback exploit:** Tampered POS terminals deliberately reject chip reads to trigger magstripe fallback processing.
- **Overlay + camera combo:** Fake bezel attached to unattended ATMs or fuel/retail terminals paired with a miniature keypad camera.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Issuer Bank | Provide cardholders real-time channel toggles (domestic/international, ATM, POS, contactless) and custom per-channel limits <a href="#ref-1">[1]</a>. |
| Regulatory | Issuer / Acquirer Bank | Reverse failed ATM/POS debits within prescribed TATs (T+5 days) and pay proactive ₹100/day compensation for delays beyond TAT <a href="#ref-2">[2]</a>. |
| Atlas guidance | Issuer Bank | Block or strictly risk-score magstripe fallback transactions for chip-enabled cards, apply geo-velocity ("impossible travel") rules across ATM withdrawals, and enforce EMV cryptogram (ARQC) validation. |
| Atlas guidance | Acquirer Bank | Run periodic physical tamper inspections on unattended ATMs/terminals and alert on terminals with abnormal chip-to-magstripe fallback ratios. |

## Watch-outs and validation

- **Legitimate lookalikes:** Physically damaged EMV chips forcing genuine fallback, rural ATMs with transient reader errors, and foreign travel with genuine POS usage.
- **Signals needed:** POS entry mode (chip vs. magstripe vs. fallback), terminal ID, ATM geo-coordinates, ARQC validation status, and PIN verification result.
- **Staging validation:** Simulate a fallback-entry-mode auth on a chip-enabled test card and verify risk-engine alerting/decline behavior.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Master Direction – Credit Card and Debit Card – Issuance and Conduct Directions, 2022</em>, <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12300">RBI Master Direction 12300</a>.</li>
  <li id="ref-2">Reserve Bank of India, <em>Harmonisation of Turn Around Time (TAT) and customer compensation for failed transactions</em>, <code>RBI/2019-20/67</code> (Sep 20, 2019), <a href="https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0">RBI Notification 11693</a>. <strong>Superseded (Dec 24, 2026):</strong> consolidated into RBI <em>Digital Payments - Customer Protection Directions, 2026</em>, <code>RBI/DPSS/2026-27/484</code>, §4 / Table 1, <a href="https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&amp;Mode=0">RBI Notification 13807</a>.</li>
</ol>
