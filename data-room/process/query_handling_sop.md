*Simulated teaching material — Star Health is a real company, but this document, its people and data are fictional. See README.md.*

# Query Handling SOP (Contact Centre and Provider Helpdesk)

*Simulated for teaching. All names, systems and numbers are fictional.*

**Owner:** Head of Contact Centre  |  **Version:** 3.4  |  **Last reviewed:** 18 Mar 2025

## Purpose
Make sure every customer, hospital and internal query gets a correct, sourced answer first time, and that each interaction is recorded in a way we can audit.

## 1. Intake
1. Queries arrive by phone, WhatsApp, email and the hospital helpdesk line. Phone and helpdesk contacts are logged by the agent during or immediately after the call. WhatsApp and email are logged automatically.
2. **Every query is categorised at logging.** The agent picks one of five intents from the dropdown: coverage/wording, claim or pre-authorisation status, network hospital, policy servicing, complaint/other. The intent cannot be left blank.
3. Before answering any coverage question the agent **verifies the customer** (name, date of birth, policy number) and **checks which product and wording version the policy is on** in the policy-admin screen. The agent records it in `product_version`. A coverage answer must not be given until the version is confirmed.

| Intent | Queue |
|---|---|
| Coverage / wording | General-L1 |
| Claim or pre-authorisation status | Status desk (hospital calls: Provider helpdesk) |
| Network hospital | General-L1 |
| Policy servicing | Servicing |
| Complaint / other | Grievance cell (within 24 hours) |

## 2. Handling
4. L1 agents answer using the **Confluence knowledge base (KB)**. The KB is the single source of truth. The agent quotes the KB article number in the query record.
5. Where KB search returns no result, the agent escalates to the L2 desk within 15 minutes and does not answer from memory or from a PDF found elsewhere.
6. Where two KB articles disagree, the agent uses the article marked authoritative by Knowledge Management, and reports the pair through the "KB issue" form the same day.
7. **KB articles are reviewed at least every 90 days** by their owner. Articles not reviewed in 180 days are archived.
8. Agents do not key a customer's diagnosis, national ID number or full member number into free-text fields. Where a customer sends such details on WhatsApp, the agent advises them not to share health details on the channel, and uses the masking button before the record is saved.
9. For pre-authorisation or claim status, the agent reads the stage and last-update time from the claims system and states them. The agent does not estimate decision times.
10. A query may be transferred at most once. A second transfer needs the Team Leader's approval.

## 3. Closure
11. Close the query once the customer confirms, or after 24 hours without response on messaging channels.
12. Repeat queries within 10 minutes about the same matter are linked to the original, not logged as new.

## 4. Quality
13. Target average handle time for calls: **6 minutes**; coverage calls up to 9 minutes. Targets are shown in red on the agent dashboard.
14. The Quality team audits at least 1,000 queries a quarter, checking answer correctness against the policy wording **for the customer's version**, and records the result in `qa_audit`. Target: 95% correct.
15. Target first-contact resolution: 80%. Target KB search success: 95% of searches return a relevant article.
16. CSAT target: 4.2 out of 5.
