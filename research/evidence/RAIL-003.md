# Evidence ledger — RAIL-003

**Record ID:** `RAIL-003`  
**Record Title:** IMPS, NEFT & RTGS Failed-Transaction TAT & Reconciliation  
**Product:** `imps-neft-rtgs`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-29`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `RAIL-003-001` | `official` | Beneficiary bank must auto-reverse failed uncredited IMPS transactions latest on T+1 day. | RBI TAT Harmonisation Circular, 2019 | `Annex (IMPS)` | IMPS member banks; in force | `superseded` |
| `RAIL-003-2026-TAT` | `official` | Failed digital payment transactions across authorised payment systems must be resolved within consolidated TAT limits with delay compensation; repeals 2019 TAT circular `RBI/2019-20/67`. | RBI Digital Payments - Customer Protection Directions, 2026 (`RBI/DPSS/2026-27/484`) | `§4, Table 1` | Authorised payment systems; effective Dec 24, 2026 | `verified` |
| `RAIL-003-002` | `official` | Banks must pay Rs.100 per day of delay beyond T+1 automatically without waiting for customer complaint. | RBI TAT Harmonisation Circular, 2019 | `Annex (IMPS)` | IMPS member banks; in force | `superseded` |
| `RAIL-003-003` | `atlas` | Reconcile IMPS RRN and NEFT/RTGS UTR switch files each clearing cycle and auto-post delay compensation alongside reversals. | Atlas guidance | `Analytical recommendation` | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0`
- `https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&Mode=0`
