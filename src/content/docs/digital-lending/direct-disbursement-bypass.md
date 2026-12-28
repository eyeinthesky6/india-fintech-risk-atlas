---
title: Direct Disbursement Bypass & Pool Account Risk
description: LEND-003 — Prohibited pass-through/pool accounts between REs and borrowers, misrouted repayments, and fee-netting errors.
recordId: LEND-003
products:
  - digital-lending
recordType: operational-failure
theme: reconciliation-disputes-protection
lifecycle:
  - settlement
  - reconciliation
  - dispute
actors:
  - regulated-entity
  - lsp
  - borrower
evidenceLayers:
  - official
  - atlas
reviewStage: source-checked
lastSourceCheck: "2026-12-28"
---

## What it is

Under RBI's *Digital Lending Directions, 2025*, all loan disbursements and repayments must move **directly** between the bank account of the Regulated Entity (RE) and the bank account of the borrower—never through a pass-through or pool account controlled by an LSP or third party (except narrowly permitted statutory or co-lending cases).

Violations and operational failures occur when an LSP collects borrower EMIs into its own operating/nodal account, deducts undisclosed fees before forwarding loan proceeds, or disburses funds into a wallet/merchant account that is not the borrower's verified bank account.

## Impact

- **Borrowers:** Delayed EMI credit causing wrongful late fees/adverse bureau marks, missing loan proceeds, and disputed deductions.
- **REs & LSPs:** Direct breach of RBI Digital Lending Directions, reconciliation breakdowns, and risk of fund misappropriation if the LSP faces insolvency or fraud.

## Common patterns

- **Hidden fee netting:** Disbursal amount sent to the borrower is reduced by an LSP-level processing fee routed separately, diverging from the principal disclosed on the loan contract.
- **LSP-controlled repayment wallet:** Borrowers repay into an LSP virtual account or wallet that sweeps to the RE in delayed batches, triggering false DPD/overdue flags.
- **Non-borrower beneficiary payout:** Consumer-loan proceeds routed straight to an unrelated third-party account or unverified wallet without explicit end-use exception.

## What to do

| Basis | Owner | Action |
|---|---|---|
| Regulatory | Regulated Entity (RE) | Route all disbursements and repayments directly between the borrower's bank account and the RE's bank account without third-party/LSP pool accounts, save explicitly exempted cases <a href="#ref-1">[1]</a>. |
| Regulatory | Regulated Entity (RE) | Ensure any fee or charge payable to an LSP is paid directly by the RE—never deducted from the borrower or collected into an LSP account <a href="#ref-1">[1]</a>. |
| Atlas guidance | Regulated Entity (RE) | Verify penny-drop/account-holder name match on the borrower's destination bank account before disbursement, and run automated daily checks ensuring 100% of repayment credits settle directly into RE-owned accounts. |

## Watch-outs and validation

- **Legitimate lookalikes:** Specific RBI-permitted exceptions such as disbursals exclusively for statutory/regulatory mandates or direct merchant-settlement cases explicitly covered by the Directions (e.g. genuine education/health-purpose loans with documented controls).
- **Signals needed:** Beneficiary IFSC/account hash, penny-drop name match score, disbursement UTR origin account, repayment credit account ID, and fee-invoice payer entity.
- **Staging validation:** Attempt a disbursement to a pool/non-borrower account ID in staging and confirm automatic hard block prior to NEFT/IMPS/UPI dispatch.

## References and review history

<ol class="atlas-refs">
  <li id="ref-1">Reserve Bank of India, <em>Reserve Bank of India (Digital Lending) Directions, 2025</em> (May 8, 2025), <a href="https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12848">RBI Master Direction 12848 (May 8, 2025)</a>. Applies to REs and their outsourced LSPs/DLAs.</li>
</ol>
