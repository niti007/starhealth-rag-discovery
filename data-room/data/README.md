# Policy Desk data files

*Star Health and Allied Insurance is a real company (https://www.starhealth.in). The policies, wordings, products, claims, people, interviews, circulars and numbers in this case are a realistic simulation built for teaching and do not represent Star Health's actual products, data, staff or customers. Product names and UINs are fictional.*

Everything in this folder is synthetic. Every identifier (policy, member, claim, pre-auth, grievance, ombudsman, KB, document and
search IDs, phone numbers, Aadhaar-like and PAN-like numbers) is deliberately fake: phones are in the 9000000xxx range, Aadhaar-like
numbers fail their checksum and PAN-like values do not match the real pattern. All money is in USD (columns end `_usd`). Treat
everything as confidential anyway. Nothing here has been cleaned.

Period: Q3 2026 (2026-07-01 to 2026-09-30). Extracts were pulled on 2026-10-15. "Today" in the case is 2026-10-20.

## Files

**query_log.json** is a stratified sample of Q3 2026 contacts (about 1.2% of full volume) from four systems: the contact-centre CRM,
the WhatsApp platform, the provider-desk log and the mailbox. The four channels have different fields, status vocabularies and
timestamp formats (ISO with offset, UTC `Z`, epoch milliseconds, `DD/MM/YYYY HH:MM IST`, and naive timestamps). Intent and topic
labels are typed by different people and have several spellings. Some rows were exported twice. Some fields are blank. Free text
was not scrubbed. The fields starting `qa_`, `qa`, `audit_` hold the quality-audit result for the audited subset only.

**claims_extract.csv** has one row per claim registered in Q3 2026: policy and member, wording version applied, claim type,
hospital, dates, amounts, status, denial reason, the clause cited, the three pre-auth clocks for cashless claims (first decision,
end-to-end pre-auth, discharge authorisation, all in hours), the processor and the grievance ID if one was raised. Room-rent
component columns are filled only where the deduction was calculated that way.

**policies.csv** has one row per policy: product, UIN and wording version, term, first issue date, the date of the last issue or
renewal, sum insured, deductible, riders (with the date each rider took effect), holder, city and members. The wording version is
the one in force at the last issue or renewal.

**grievances_ombudsman.csv** has one row per grievance, with the outcome, the resolution reason, the amount restored and, where the
case went on, the Insurance Ombudsman complaint, award and interest.

**kb_search_log.json** is the search log of the internal knowledge base (KB portal and CRM sidebar) for Q3 2026: query text, user,
team, number of results returned and the top and clicked KB article.

**csat_survey.csv** has the post-contact satisfaction responses (score 1 to 5) linked to query IDs.

**agent_roster.csv** lists the Policy Desk staff by team: contact centre, provider helpdesk, claims and grievance cell.

**monthly_cost_sheet.csv** has the monthly cost of the Policy Desk in USD and the full contact-centre volume
(`contact_centre_queries`). `queries_in_data_room_extract` is the number of unique contact-centre rows for that month in query_log.json.

**hospital_network.csv** is the hospital master: empanelment status, tier, beds, specialities and the single private room tariff.

Related files: the document registry and the knowledge-base export live in `corpus/`, and the vendor pilot sample is in `vendor_pilot/`.
All JSON files here have an object at the top level, and each carries a `_disclaimer` field.
