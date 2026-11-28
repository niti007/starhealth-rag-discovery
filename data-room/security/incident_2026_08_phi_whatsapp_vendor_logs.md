*Simulated teaching material — Star Health is a real company, but this document, its people and data are fictional. See README.md.*

# Incident Report SEC-2026-08: Customer health information found in vendor conversation logs

*Simulated for teaching. All identifiers in this report are fictional.*

**Classification:** Personal health information retained outside Star Health systems, Severity 2  |  **Report owner:** Meenakshi Iyer (Compliance Officer and DPO)  |  **Date of event:** found 12 August 2026 (transcript pasted between 31 March and 28 May 2026)  |  **Closed:** 25 September 2026

## Summary
On 12 August 2026 at about 16:40 IST, the Compliance team scanned a conversation export that the vendor DocuChat AI Pvt Ltd had supplied to Digital for the pilot post-mortem. The export covered pilot conversations from 31 March to 28 May 2026. It contained one entry in which a contact-centre agent had **pasted an entire WhatsApp conversation with a member** into the vendor's chat window and asked "what should I tell him". The pasted transcript included the member ID (SH-M-9000417), a named diagnosis, hospital admission dates and a partly masked phone number (9000000xxx format). The export, and the vendor's live logs, held the text for more than 30 days after the end of the pilot.

## Impact
- One member's diagnosis and member ID, held by an external service provider, for a period longer than the circular SIM-REG-2026-007 allows (30 days from capture).
- No evidence in the vendor's access logs that anyone outside the vendor's support and engineering staff opened the entry. The vendor could not state who inside its team had.
- The member has been notified (13 August), and has not complained.
- The full pilot export (3,100 answers) was keyword-scanned for member IDs and ID-like numbers; one entry matched. Free-text scanning for diagnoses has not been completed.

## Contributing factors
1. Agents were told to ask "policy questions only", but the chat window accepted any text, and no redaction ran before text left Star Health.
2. The contract (signed 20 February 2026, before SIM-REG-2026-007 was issued) allows log retention for the engagement plus 90 days. The security questionnaire returned by the vendor said 30 days.
3. The Compliance Officer reviewed the contract after signature, not before the pilot started.
4. There is no scanning of query text, call notes or WhatsApp messages for member IDs or diagnoses in the contact centre, so nobody had a measure of how often health information is pasted into free text.
5. The pilot ended on 28 May with no recorded step to confirm deletion.
6. The first notification to IRDAI was sent on 13 August at 12:15 IST, **19 hours 35 minutes** after awareness. Whether the six-hour clock in SIM-REG-2026-007 applied (a "breach") or not (a "security incident" with no evidence of access) was disputed internally.

## Actions
| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Written instruction to the vendor to delete all logs and exports, and to send a deletion certificate | DPO | Vendor confirmed deletion by email on 21 August. Certificate **not received** |
| 2 | Notify the member | Grievance cell | Done 13 August |
| 3 | Notify IRDAI | DPO | Done 13 August, 12:15 IST |
| 4 | Scan the full pilot export for diagnoses and identifiers | DPO / Digital | Partially complete |
| 5 | Add a redaction layer (member ID, phone, national ID, diagnosis text) in front of any external model or vendor | Digital | Open |
| 6 | Vendor audit under SIM-REG-2026-007, clause 3.1, and a register of vendors that receive health information | DPO | Open |
| 7 | DPIA required before any new system processes query, call or claims text | DPO | Standing requirement. Six DPIAs are queued |
| 8 | Measure how much health information appears in free text across the query log | DPO / MIS | Open |

## Regulatory notes
Assessed under the Digital Personal Data Protection Act, 2023 (comparable to HIPAA together with state privacy laws such as the CCPA) and IRDAI circular SIM-REG-2026-007 (health information held by outsourced and AI service providers, effective 1 June 2026). The circular requires identifiers and diagnosis details to be masked before text is sent to a service provider unless the provider needs them and the purpose is recorded (clause 2.2), logs to be kept for no more than 30 days (clause 2.3), and a breach involving health information to be reported to the Authority within 6 hours of awareness (clause 2.4). The circular took effect after the pilot contract was signed; the pilot's final month fell under it. Legal's view is that clause 2.4 applied only to a breach, and that no evidence of access was found. This view has not been tested with the Authority.
