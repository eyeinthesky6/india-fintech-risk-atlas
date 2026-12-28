# Evidence ledger — PPI-OVERVIEW

**Record ID:** `PPI-OVERVIEW`  
**Record Title:** Prepaid Payment Instruments (Wallets & PPIs) Architecture  
**Product:** `wallets-ppi`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-28`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `PPI-OV-001` | `official` | PPI issuers must apply KYC/AML safeguards and enforce load/outstanding caps matching the PPI tier. | RBI Master Direction on PPIs (2021; updated Sep 30, 2026) | `§§6, 9, 14` | Bank & non-bank PPI issuers; in force | `verified` |
| `PPI-OV-002` | `official` | Non-bank PPI issuers must maintain outstanding balance in an escrow account with a scheduled commercial bank. | RBI Master Direction on PPIs (2021; updated Sep 30, 2026) | `§12` | Non-bank PPI issuers; in force | `verified` |
| `PPI-OV-003` | `official` | PPI issuers must maintain a Board-approved Information Security Policy and risk management framework. | RBI Master Direction on PPIs (2021; updated Sep 30, 2026) | `§15` | Bank & non-bank PPI issuers; in force | `verified` |
| `PPI-OV-004` | `official` | Failed PPI transactions follow underlying rail or PPI wallet auto-reversal TAT and compensation rules. | RBI TAT Harmonisation Circular, 2019 | `Annex (Prepaid Payment Instruments)` | Authorised payment systems; in force | `verified` |
| `PPI-OV-005` | `atlas` | Maintain separate ledgers per PPI tier and enforce hard server-side caps before authorising loads or debits. | Atlas guidance | `Analytical recommendation` | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12156`
- `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0`
