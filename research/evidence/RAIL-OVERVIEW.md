# Evidence ledger — RAIL-OVERVIEW

**Record ID:** `RAIL-OVERVIEW`  
**Record Title:** IMPS, NEFT & RTGS Architecture & Risk Boundaries  
**Product:** `imps-neft-rtgs`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-29`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `RAIL-OV-001` | `official` | Commercial banks must maintain Board-approved digital payment security governance, general controls, and robust MFA across internet/mobile banking. | RBI Digital Payment Security Controls Directions, 2026 | `Ch. II–V §§25, 29, 42` | Commercial banks; in force | `verified` |
| `RAIL-OV-002` | `official` | Banks/PSPs must implement additional factor authentication aligned with transaction risk and regulatory exemptions. | RBI Authentication Mechanisms Directions, 2025 | `Para 1–6` | Banks & PSPs; in force | `verified` |
| `RAIL-OV-003` | `official` | Failed IMPS transfers unable to credit beneficiary must be auto-reversed latest on T+1 day with Rs.100/day penalty beyond T+1. | RBI TAT Harmonisation Circular, 2019 | `Annex (IMPS)` | IMPS member banks; in force | `superseded` |
| `RAIL-OVERVIEW-2026-TAT` | `official` | Failed digital payment transactions across authorised payment systems must be resolved within consolidated TAT limits with delay compensation; repeals 2019 TAT circular `RBI/2019-20/67`. | RBI Digital Payments - Customer Protection Directions, 2026 (`RBI/DPSS/2026-27/484`) | `§4, Table 1` | Authorised payment systems; effective Dec 24, 2026 | `verified` |
| `RAIL-OV-004` | `atlas` | Apply unified customer-level outbound velocity scoring across UPI, IMPS, NEFT, and RTGS combined. | Atlas guidance | `Analytical recommendation` | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13642`
- `https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&Mode=0`
- `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0`
- `https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&Mode=0`
