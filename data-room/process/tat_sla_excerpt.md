*Simulated teaching material — Star Health is a real company, but this document, its people and data are fictional. See README.md.*

# Turnaround Targets (TAT) and Service Levels: Policy Desk Excerpt

*Simulated for teaching. All names, systems and numbers are fictional. Extract prepared by Compliance and MIS for the Policy Desk; if this extract and the circular differ, the circular wins.*

**Owner:** Compliance Officer  |  **Version:** 1.3  |  **Last reviewed:** 9 Apr 2026

## 1. Regulatory targets

| Target | Time | Source | Applies to |
|---|---|---|---|
| Cashless decision on a pre-authorisation request | **1 hour** from receipt of a complete request | SIM-REG-2024-005, clause 2.4 | Policies issued or renewed on or after 2024-04-01 |
| Final authorisation for discharge | **3 hours** from the hospital's discharge request | SIM-REG-2024-005, clause 2.5 | Same |
| Digital status for hospitals | Updated within **15 minutes** of each change | SIM-REG-2026-003, clause 2.3 (effective 2026-04-01) | Network hospitals |
| Claim settlement | **30 days** from the last required document, interest at 2% above the bank rate if late | Policy wordings and claims SOP | All claims |
| Grievance acknowledgement | **3 days** | SIM-REG-2025-009, clause 2.1 (effective 2025-09-01) | All grievances |
| Grievance resolution | **14 days** | SIM-REG-2025-009, clause 2.1 | All grievances |
| Ombudsman award compliance | **30 days** from the complainant's acceptance. A complainant may seek compensation up to USD 53,608 (₹50 lakh) before the Insurance Ombudsman; this is the maximum that may be sought, not a cap on awards. | SIM-REG-2025-009, clause 2.4; Insurance Ombudsman rules | All awards |

*Note on older wordings.* The wordings of the pre-circular era (for example Everyday Health Shield V1 and V2) print a **2-hour** cashless decision and a **4-hour** discharge authorisation. The circular targets above are the binding ones for any policy issued or renewed on or after 2024-04-01. Some claim letter templates still quote the older figures.

## 2. Internal definitions (as used in MIS reports)
- **Pre-auth TAT, first decision (clock 1):** the time from `requested_at` (the moment the hospital's request is complete in the system) to `first_decision_at` (approved, rejected or query raised). A raised query does not stop the clock. If the hospital's request was incomplete, the clock starts when the missing document arrives. This is the clock the 1-hour regulatory target is measured on.
- **Pre-auth TAT, end to end (clock 2):** the time from `requested_at` to the final authorisation, including any query loops with the hospital. **This is the figure the MIS dashboard shows (as a median).** It is not the clock the regulator measures.
- **Discharge TAT:** the time from the hospital's discharge request to `final_auth_at`.
- **Breach (1 hour):** first-decision TAT greater than 60 minutes. **Breach (3 hours):** discharge TAT greater than 180 minutes.
- **Handle time (contact centre):** talk time plus after-call work, per contact, from the telephony and WhatsApp platforms. Email handle time is estimated by the agent.
- **First-contact resolution:** a query that is not repeated by the same member on the same matter within 7 days.
- **Grievance TAT:** from the date the grievance is received (not the date it is logged) to the date the final reply is sent.
- **KB search success:** a search is counted as successful if it returns at least one result. The search platform does not record whether the result was relevant.
- **Overturn:** a claim decision reversed, in full or in part, after a grievance or an ombudsman award.

## 3. Internal targets
| Measure | Target |
|---|---|
| Pre-auth first decision within 1 hour | 95% of requests |
| Discharge authorisation within 3 hours | 95% of requests |
| Contact-centre average handle time | 6 minutes (coverage queries up to 9) |
| Grievances acknowledged within 3 days | 100% |
| Grievances resolved within 14 days | 95% |

## 4. Reporting
- MIS publishes the **median end-to-end** pre-auth TAT (clock 2) on the Claims dashboard each week. It does not publish the first-decision median or the share breaching. The percentage of requests breaching the 1-hour and 3-hour limits is reported to the regulator in the quarterly return (SIM-REG-2026-003, clause 3.1) and to the Head of Claims on request.
- Timestamps in the claims system are stored in IST, with no timezone marker. Timestamps from the telephony and WhatsApp platforms are stored in UTC or epoch milliseconds; MIS converts them before reporting.
