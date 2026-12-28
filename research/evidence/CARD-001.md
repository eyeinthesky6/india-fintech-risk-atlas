# Evidence ledger — CARD-001

**Record ID:** `CARD-001`  
**Record Title:** Card-on-File Tokenisation (CoFT) & Cryptogram Validation  
**Product:** `cards`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-28`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `CARD-001-01` | `official` | Entities other than card issuers and card networks must not store actual card data (PAN/CVV); CoFT tokens replace stored PANs, with last four digits and issuer name permitted for tracking. | RBI Tokenisation – Card Transactions (CoFT) | `CO.DPSS.POLC.No.S-516/02-14-003/2021-22` | Payment system participants, PAs, and merchants; in force | `verified` |
| `CARD-001-02` | `official` | Digital payment transactions require at least two distinct authentication factors, with at least one dynamic factor for non-card-present transactions unless exempted. | RBI Authentication Mechanisms for Digital Payment Transactions Directions, 2025 | `RBI/2025-26/79` | Domestic payment system providers; compliance Apr 1, 2026 | `verified` |
| `CARD-001-03` | `atlas` | PAs should monitor cryptogram-validation decline spikes, enforce domain binding, and scan logs for inadvertent PAN retention. | Atlas guidance | Analytical recommendation | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12159&Mode=0`
- `https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&Mode=0`
