# Evidence ledger — RAIL-001

**Record ID:** `RAIL-001`  
**Record Title:** Beneficiary Verification, Misdirected Credits & Name Mismatches  
**Product:** `imps-neft-rtgs`  
**Review Stage:** `source-checked`  
**Last Source Check:** `2026-12-28`  

---

## Assertion Ledger

| Claim ID | Evidence Layer | Exact Claim Statement | Primary Source Title | Exact Section Locator | Scope & Effective Status | Verification Result |
|---|---|---|---|---|---|---|
| `RAIL-001-001` | `official` | Banks must maintain robust authentication and session security controls for digital payment initiation and beneficiary management. | RBI Digital Payment Security Controls Directions, 2026 | `Ch. III–V §42` | Commercial banks; in force | `verified` |
| `RAIL-001-002` | `official` | Banks must apply risk-aligned MFA before authorising new payees or high-value outbound transfers. | RBI Authentication Mechanisms Directions, 2025 | `Para 1–6` | Banks & PSPs; in force | `verified` |
| `RAIL-001-003` | `atlas` | Run pre-transfer beneficiary name checks where supported, warn on nickname mismatch, and enforce cooling-off/maker-checker on new beneficiaries. | Atlas guidance | `Analytical recommendation` | Operational guidance | `verified` |

---

## Referenced URLs Register
- `https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13642`
- `https://rbi.org.in/Scripts/NotificationUser.aspx?Id=12898&Mode=0`
