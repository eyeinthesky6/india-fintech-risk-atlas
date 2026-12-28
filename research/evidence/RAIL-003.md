# Evidence ledger — RAIL-003

**Record ID:** `RAIL-003`  
**Record Title:** IMPS, NEFT & RTGS Failed-Transaction TAT & Reconciliation  
**Product:** `imps-neft-rtgs`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-28`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `RAIL-003-001` | `official` | Beneficiary bank must auto-reverse failed uncredited IMPS transactions latest on T+1 day. | RBI TAT Harmonisation Circular, 2019 | `Annex (IMPS)` | IMPS member banks; in force | `verified` |
| `RAIL-003-002` | `official` | Banks must pay Rs.100 per day of delay beyond T+1 automatically without waiting for customer complaint. | RBI TAT Harmonisation Circular, 2019 | `Annex (IMPS)` | IMPS member banks; in force | `verified` |
| `RAIL-003-003` | `atlas` | Reconcile IMPS RRN and NEFT/RTGS UTR switch files each clearing cycle and auto-post delay compensation alongside reversals. | Atlas guidance | `Analytical recommendation` | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0`
