*Simulated teaching material — Star Health is a real company, but this document, its people and data are fictional. See README.md.*

# Claims Handling SOP

*Simulated for teaching. All names, systems and numbers are fictional.*

**Owner:** Head of Claims  |  **Version:** 5.2  |  **Last reviewed:** 12 Mar 2025

## Purpose
Make sure every claim is decided on the terms that actually apply to the policyholder, inside the regulatory and internal turnaround targets, and that every deduction or denial can be explained in a letter that cites the right clause.

## 1. Intake
1. Claims arrive through two routes: **cashless** (a network hospital sends a pre-authorisation request, then a final bill) and **reimbursement** (the customer sends bills and documents). Each is logged in the claims system with the policy number, member ID, admission date and claim type. The claim type cannot be left blank.
2. **Before any decision, the processor confirms the wording version that applies to the policy.** The version is the one in force at the policy's last issue or renewal, and it is read from the policy-admin record, not from the product's current wording. The processor records it in the field `wording_version_applied`. It must never be left at the product default.
3. The processor checks, for the admission date on the claim: waiting periods served (counting from first inception with continuous cover), riders in force on that date (a rider applies only to a hospitalisation that begins on or after its effective date), the room-rent rule and any sub-limits of that wording version.
4. Every claim is routed by type and amount to a queue:

| Claim | Queue |
|---|---|
| Cashless pre-authorisation | Cashless-MO (medical officer) |
| Cashless final bill / discharge authorisation | Cashless-MO |
| Reimbursement up to USD 1,200 | Processing-A |
| Reimbursement above USD 1,200 | Processing-B, with medical officer review |
| Any claim flagged by the fraud rules | SIU (special investigation) |

## 2. Handling
5. **A claim may be denied or reduced only by a medical officer or a processor with delegated authority**, and never on the strength of a knowledge-base article alone. The clause of the wording and the circular, where one applies, must be cited in the file note.
6. Where a circular changes a term (for example a waiting-period ceiling), the circular overrides the filed text of an older wording, from the policy's next issue or renewal after the circular's effective date. The file note must say which applied.
7. Every denial or deduction above USD 1,200 requires a **second reviewer** who confirms the wording version and the clause. Smaller deductions are sampled by the Quality team.
8. The decision letter is generated from the **letter template** for the product and the wording version recorded in `wording_version_applied`. Templates are reviewed every six months and whenever a wording or circular changes. A letter must never be edited by hand to change a clause reference.
9. A cashless decision must be given within one hour of a complete request, and final discharge authorisation within three hours of the discharge request (see `tat_sla_excerpt.md`). Where a document is missing, the officer raises a **query** in the system the same hour, so that the status the hospital sees changes.
10. Claims are settled within **30 days** of the last required document. Where settlement is late, interest at 2% above the bank rate is added automatically.

## 3. Closure
11. A claim is closed when payment is made or a final denial letter is issued. A closed claim can be reopened once, by the grievance cell, on a grievance or an ombudsman direction.
12. Every grievance overturned or upheld for the customer carries a **reason code**, chosen by the grievance cell from a fixed list (`wording_version_misapplied`, `waiting_period_misapplied`, `room_rent_calculation_error`, `document_requirement_excess`, `medical_necessity_reversed`, `agent_misinformation`, `procedural_delay_compensation`, and, where the customer's complaint is not upheld, `no_error_found`, `exclusion_applies` or `withdrawn_by_customer`). The reason is reported monthly to the Head of Claims.
13. An ombudsman award is paid within 30 days of the complainant's acceptance. The award is recorded against the claim, with interest shown separately.

## 4. Quality
14. Target: **zero** claims decided under a wording version other than the one in the policy-admin record. Quality samples 3% of closed claims a month and checks the recorded version against the policy-admin record.
15. Target: grievances upheld for the customer below 10% of grievances received.
16. Processors must not copy a customer's diagnosis or identifier into a free-text note outside the claim record. Notes that quote a clause quote it by number (for example "EHS V2 Sec 4.2"), not by pasting the text.
