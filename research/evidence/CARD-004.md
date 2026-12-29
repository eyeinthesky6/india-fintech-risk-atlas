# Evidence ledger — CARD-004

**Record ID:** `CARD-004`  
**Record Title:** ATM/POS Skimming, Magstripe Fallback & Shimming  
**Product:** `cards`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-29`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `CARD-004-01` | `official` | Issuers must allow cardholders to toggle ATM/POS/contactless/international channels and set custom spend limits. | RBI Card Issuance & Conduct Master Direction, 2022 | `Ch. VI / Ch. II` | Scheduled commercial banks & NBFC card issuers | `verified` |
| `CARD-004-02` | `official` | Failed POS/e-commerce card transactions must be auto-reversed within T+5 days with ₹100/day compensation beyond TAT. | RBI TAT Harmonisation Circular, 2019 | `RBI/2019-20/67 Annex` | Authorised payment systems; in force | `superseded` |
| `CARD-004-2026-TAT` | `official` | Failed digital payment transactions across authorised payment systems must be resolved within consolidated TAT limits with delay compensation; repeals 2019 TAT circular `RBI/2019-20/67`. | RBI Digital Payments - Customer Protection Directions, 2026 (`RBI/DPSS/2026-27/484`) | `§4, Table 1` | Authorised payment systems; effective Dec 24, 2026 | `verified` |
| `CARD-004-03` | `atlas` | Monitor chip-to-magstripe fallback ratios per terminal, enforce ARQC validation, and apply impossible-travel checks across ATM withdrawals. | Atlas guidance | Analytical recommendation | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12300`
- `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0`
- `https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&Mode=0`
