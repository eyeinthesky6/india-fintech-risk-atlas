# Evidence ledger — PA-OVERVIEW

**Record ID:** `PA-OVERVIEW`  
**Record Title:** Payment Aggregator Escrow & Clearing Architecture  
**Product:** `payment-aggregator`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-29`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `PA-OV-001` | `official` | Non-bank PAs must maintain customer funds in a dedicated escrow account with a scheduled commercial bank with restricted credits/debits. | RBI Master Direction – Regulation of Payment Aggregators (2025) | `Ch. V §§16–18` | Authorised non-bank PAs; in force | `verified` |
| `PA-OV-002` | `official` | PAs must conduct merchant due diligence and background checks prior to onboarding and enabling settlements. | RBI Master Direction – Regulation of Payment Aggregators (2025) | `Ch. IV §13` | Bank & non-bank PAs | `verified` |
| `PA-OV-003` | `official` | Failed digital transactions must follow RBI TAT reversal and compensation timelines. | RBI TAT Harmonisation Circular, 2019 | `Annex Sl. 3–4` | Authorised payment systems | `superseded` |
| `PA-OVERVIEW-2026-TAT` | `official` | Failed digital payment transactions across authorised payment systems must be resolved within consolidated TAT limits with delay compensation; repeals 2019 TAT circular `RBI/2019-20/67`. | RBI Digital Payments - Customer Protection Directions, 2026 (`RBI/DPSS/2026-27/484`) | `§4, Table 1` | Authorised payment systems; effective Dec 24, 2026 | `verified` |
| `PA-OV-004` | `atlas` | Run daily automated escrow-to-merchant-payable ledger reconciliation and segregate PG routing from escrow ops. | Atlas guidance | Analytical recommendation | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12896`
- `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=11693&Mode=0`
- `https://www.rbi.org.in/scripts/NotificationUser.aspx?Id=13807&Mode=0`
