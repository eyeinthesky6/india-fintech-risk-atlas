# Evidence ledger — BBPS-OVERVIEW

**Record ID:** `BBPS-OVERVIEW`  
**Record Title:** Bharat Bill Payment System (BBPS) Architecture  
**Product:** `bbps`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-29`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `BBPS-OV-001` | `official` | NBBL acts as BBPCU providing guaranteed settlement, requiring BBPS reference numbers from initiation, and ensuring no funds flow through TSPs. | RBI BBPS Master Direction, 2024 | `§§4–6` | NBBL, BBPOUs, TSPs; effective Apr 1, 2024 | `verified` |
| `BBPS-OV-002` | `official` | Third-party bill payment system operators require authorisation under the PSS Act, 2007. | RBI BBPS Master Direction, 2024 | `§3` | Bill payment system operators; effective Apr 1, 2024 | `verified` |
| `BBPS-OV-003` | `official` | Failed bill payment transactions follow RBI TAT harmonisation auto-reversal timelines. | RBI TAT Harmonisation Circular, 2019 | `Annex` | Authorised payment systems; in force | `superseded` |
| `BBPS-OVERVIEW-2026-TAT` | `official` | Failed digital payment transactions across authorised payment systems must be resolved within consolidated TAT limits with delay compensation; repeals 2019 TAT circular `RBI/2019-20/67`. | RBI Digital Payments - Customer Protection Directions, 2026 (`RBI/DPSS/2026-27/484`) | `§4, Table 1` | Authorised payment systems; effective Dec 24, 2026 | `verified` |
| `BBPS-OV-004` | `atlas` | Surface the BBPS reference number prominently on payment receipts and automated support lookup APIs. | Atlas guidance | `Analytical recommendation` | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12616`
- `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0`
- `https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&Mode=0`
