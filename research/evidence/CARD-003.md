# Evidence ledger — CARD-003

**Record ID:** `CARD-003`  
**Record Title:** Automated BIN Attacks & Card Velocity Bursts  
**Product:** `cards`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-28`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `CARD-003-01` | `official` | Domestic CNP transactions require 2FA with a dynamic factor; non-recurring cross-border CNP transactions require risk-based validation from Oct 1, 2026. | RBI Authentication Directions, 2025 | `RBI/2025-26/79` | Payment system providers & card issuers | `verified` |
| `CARD-003-02` | `official` | Non-issuers/non-networks cannot store plain PAN/CVV and must use CoFT tokens for stored-card transactions. | RBI CoFT Tokenisation Circular, 2021 | `CO.DPSS.POLC.No.S-516/02-14-003/2021-22` | PAs & merchants; in force | `verified` |
| `CARD-003-03` | `atlas` | Apply checkout bot challenges, BIN-prefix rate limits, and decline-ratio circuit breakers while isolating sequential probing from genuine cardholders. | Atlas guidance | Analytical recommendation | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&Mode=0`
- `https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12159&Mode=0`
