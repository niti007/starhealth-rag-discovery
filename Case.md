# Star Health Policy Desk: Problem Statement

*Star Health and Allied Insurance is a real company (https://www.starhealth.in). The policies, wordings, products, claims, people, interviews, circulars and numbers in this case are a realistic simulation built for teaching and do not represent Star Health's actual products, data, staff or customers. Product names and UINs are fictional.*

*Written by the client. This is the brief we give you, in our own words. It is deliberately not a specification.*

## 1. About Star Health
Star Health was founded in 2006 and is headquartered in Chennai. It describes itself as India's first standalone health insurer ([starhealth.in/about-us](https://www.starhealth.in/about-us)). It sells individual, family, senior-citizen, women's-health, cardiac, diabetes, critical-illness, top-up and fixed-benefit health plans, and it settles claims with an in-house claims team rather than through a third-party administrator (TPA, a claims administrator). Our April 2026 results release put gross written premium for FY26 (the year to 31 March 2026) at USD 2.18 billion (₹20,369 crore), more than 15,000 network hospitals (in-network providers; our website says "over 16,000", and we have not reconciled the two) and more than 830,000 agents. These figures are from the company's FY26 results release of 30 April 2026 ([Tribune India report](https://www.tribuneindia.com/news/business/star-health-reports-a-16-increase-in-pat-of-inr-911-crores-in-fy26-vs-fy25-growth-and-operating-metrics-improve-sharply/)) and its website; they are public, and everything else in this pack is simulated.

Health insurance in India works much as it does in the US in outline: the customer pays a premium, the policy pays hospital bills up to a **sum insured** (SI, the coverage limit), and the wording (the policy contract) decides what is excluded, what waits, and what is capped. Two things are different and matter in this case. First, the insurer's regulator, **IRDAI** (comparable to a state insurance department), issues circulars that change waiting periods and turnaround times for policies already in force. Second, a policyholder is bound by the **wording version** that was in force at their last issue or renewal, not by the newest wording. A customer who renewed in February 2026 can be on a different set of terms from a customer who renewed in May.

**The unit in this case is the "Policy Desk".** It is the part of Star Health that answers questions about what a policy says and what has happened to a claim:
- a **contact centre** of **640 agents** in Chennai, Coimbatore and Hyderabad (calls, WhatsApp, email);
- a **provider (hospital) helpdesk** of **85 coordinators**, who deal with hospital insurance desks;
- an in-house **claims team** of **310 medical officers and processors**;
- a **grievance cell** of **42 staff**.

## 2. How the Policy Desk works today (as we understand it)
A customer, a hospital or an internal colleague raises a question by phone, WhatsApp, email or the hospital helpdesk line. An L1 agent logs it, picks an intent from a dropdown, and answers using our Confluence knowledge base (KB), the policy PDFs on the shared drive and the public website FAQs. Harder questions go to the claims desk. Our SOPs in `data-room/process/` describe the procedure, including a rule that agents must check which wording version the customer is on.

For a **cashless** claim (in-network direct billing), the hospital sends a pre-authorisation request (prior authorization); a medical officer decides it, and later authorises discharge. The regulatory targets are one hour for the cashless decision and three hours for the final discharge authorisation. For a **reimbursement** claim (out-of-network), the customer pays and a processor settles the claim and sends a decision letter generated from a template. Anything denied or partly deducted can become a grievance, and a grievance can become a complaint to the **Insurance Ombudsman** (an external review body, comparable to a state insurance complaint process).

We measure handle time, QA audit scores, CSAT, pre-authorisation turnaround (TAT), grievances, and the number of grievances upheld for the customer. Our support tools are a telephony platform, a WhatsApp business platform, a policy-admin system, a claims system, Confluence and a hand-kept document registry.

## 3. What leadership wants
Our CEO has asked for **a GenAI assistant that answers any policy question for customers, hospitals and our claims team, and cuts contact-centre cost and claim turnaround time by 40%.**

Other leaders have other asks: our Head of Digital wants a voice bot and a model "fine-tuned on our wordings", and the CEO wants "a bigger model" than the one our vendor used. We tried a vendor "chat with our PDFs" pilot from March to May 2026 and stopped it.

**We want AI, and we do not know how.** We don't know what to ask for, what it would cost to run, what could go wrong, or whether a chatbot is even the right thing. We want you to tell us.

## 4. Your role
You are a Forward Deployed Engineer. You have been given our "data room": raw exports, internal documents and interview transcripts, exactly as we have them. They are messy, they were assembled in a hurry, and people in the company do not always agree with each other. Do not assume anything has been cleaned or verified.

## 5. Your tasks

### Phase 1: Discover
Work out what is actually going on in the Policy Desk. Read, query and join the data. Decide what you believe, and what you cannot yet believe.
**Deliverables:** (a) a problem brief of at most two pages: what you found, with evidence references (file and record IDs); (b) a list of claims made by stakeholders that the data confirms, contradicts or cannot settle; (c) three to five success metrics a CFO would accept; (d) open questions and who you would ask.

### Phase 2: Diagnose
Compare the process we say we follow with what the data shows we actually do.
**Deliverables:** (a) a current-state flow diagram built from the query, claim and grievance histories; (b) a gap list ranking the gaps between documented and actual practice by their cost to Star Health; (c) a short statement of what you think the problem is, and what you think it is not.

### Phase 3: Architect
Design a target solution that responds to what you found, not to what was asked. You are free to choose any cloud, framework, model provider and language; justify your choices.

**Hints:** think about which data belongs in an operational database (e.g. PostgreSQL or Aurora, DynamoDB, MongoDB, Cosmos DB) and which knowledge should be searchable by meaning in a vector database or vector index (e.g. pgvector, OpenSearch, Qdrant, Pinecone, Weaviate, Chroma, Azure AI Search, S3 Vectors). Look closely at what metadata that knowledge needs to carry: product, wording version, effective dates and what supersedes what. Ask which questions need a document at all, and which need a live lookup.
**Deliverables:** (a) an architecture diagram; (b) for every component, the specific evidence in the data room that makes it necessary, and what would happen without it; (c) a view on safety, privacy and failure behaviour; (d) a cost model for a peak month against our spending constraints (see `data-room/comms/email_ceo_thread.md`); (e) the integration constraints you found and how your design respects them.

### Phase 4: Solutionise
Turn the design into a plan.
**Deliverables:** (a) a phased build plan with the smallest useful first release; (b) an evaluation plan with a test set built from the real queries and claims; (c) a business case that speaks to the 40% ask honestly, including what you would recommend we do instead or in addition; (d) risks, and how you would roll out and roll back.

## 6. Ground rules
- Treat all data as confidential, even though the values in this pack are synthetic.
- All money in this pack is in USD. A statutory or regulatory figure is also shown once in rupees, as "USD X (₹Y)". The rate used throughout is 1 USD = ₹93.27 (as of 18 Nov 2026, source: HDFC SKY / PTI quote).
- Where our documents disagree with our data, tell us. Where you cannot decide, say so and explain how you would find out.
- Every claim in your deliverables should be traceable to something in the data room.
- If you are unsure, ask rather than guess (see the cover note for who to ask).

## 7. Data room index
Everything lives under `data-room/` unless stated. All Star Health product names, UINs, circulars, hospitals and people in the pack are fictional.

| Path | What it is |
|---|---|
| `00_README_from_client.md` | Our cover note. Read first, including the caveats. |
| `org/org_chart.json`, `org/stakeholders.md` | Who is who, who wants what, and the known tensions. |
| `process/claims_sop.md` | The claims handling procedure. |
| `process/query_handling_sop.md` | The contact-centre and hospital-desk query procedure. |
| `process/circular_rollout_process.md` | How a regulator circular is supposed to reach wordings, templates and the KB. |
| `process/tat_sla_excerpt.md` | Regulatory and internal turnaround targets, and how we define them. |
| `transcripts/01_ceo_vikram_natarajan.md` | Discovery call: CEO. |
| `transcripts/02_head_of_digital_rhea_kapoor.md` | Discovery call: Head of Digital. |
| `transcripts/03_head_of_claims_dr_suresh_pillai.md` | Discovery call: Head of Claims. |
| `transcripts/04_medical_officer_dr_fatima_sheikh.md` | Discovery call: claims medical officer. |
| `transcripts/05_cc_agent_karthik_ramesh.md` | Discovery call: contact-centre L1 agent. |
| `transcripts/06_hospital_desk_joseph_dsouza.md` | Discovery call: insurance desk at a network hospital in Coimbatore. |
| `transcripts/07_dpo_meenakshi_iyer.md` | Discovery call: Compliance Officer and Data Protection Officer. |
| `transcripts/08_head_of_product_arjun_menon.md` | Discovery call: Head of Product (owner of the wordings). |
| `transcripts/09_policyholder_kavitha_balan.md` | Discovery call: a policyholder. |
| `vendor_pilot/invoice_docuchat_ai_2026.md` | Invoice summary for the Mar-May 2026 vendor pilot. |
| `vendor_pilot/postmortem_docuchat_pilot.md` | Our internal post-mortem of that pilot. |
| `vendor_pilot/pilot_transcripts_sample.json` | A sample of pilot question-and-answer records from the vendor's export. |
| `corpus/policy_wordings/` | Wordings for the ten products, every version, as Markdown and PDF (`<CODE>_V<n>.md` and `.pdf`; `HRS_V2.docx` as well). The EHS V2 and WWP V1 PDFs contain real tables. |
| `corpus/riders_endorsements/` | Four riders (`RDR-*.md`), three text endorsements (`END-0011`, `END-0014`, `END-0022`) and `END-0019.pdf`, a scanned image. |
| `corpus/circulars/` | Simulated regulator circulars `SIM-REG-2024-005`, `SIM-REG-2026-014` and four smaller ones. |
| `corpus/internal_kb/confluence_export.json` | Export of our internal knowledge base, as is. |
| `corpus/website_faqs/faqs.md` | A copy of the public website FAQ page. |
| `corpus/document_registry.csv` | Our hand-maintained register of documents, versions and effective dates. |
| `data/query_log.json` | Q3 2026 contact-centre, WhatsApp, hospital-desk and email queries. Different fields per channel. |
| `data/claims_extract.csv` | Q3 2026 claims, with the wording version applied and any pre-authorisation timestamps. |
| `data/policies.csv` | The policy master for the policies in the extract, with product and version. |
| `data/grievances_ombudsman.csv` | Grievances and Insurance Ombudsman cases. |
| `data/kb_search_log.json` | What agents typed into KB search, and what came back. |
| `data/csat_survey.csv` | Customer satisfaction survey responses. |
| `data/agent_roster.csv` | Contact-centre agents and sites. |
| `data/monthly_cost_sheet.csv` | Monthly cost figures from Finance. |
| `data/hospital_network.csv` | Network hospital list. |
| `integrations/policy_admin_api_openapi.yaml` | Our policy-admin system's API: policy lookup, pre-authorisation status, network hospital search. |
| `integrations/claims_db_schema.sql` | Schema of the claims database. |
| `security/incident_2026_08_phi_whatsapp_vendor_logs.md` | Report on incident SEC-2026-08. |
| `comms/slack_claims_leads.json` | The claims leads' Slack channel for Q3 2026. |
| `comms/email_ceo_thread.md` | An email thread in which the 40% ask and the budget conditions were set. |
| `../generator/generate.py` | (Repo root.) The seeded generator for the machine-generated files in `data/` and `corpus/`. Not needed for the case. |
