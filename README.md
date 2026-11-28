# Star Health Policy Desk: a teaching case study

*Star Health and Allied Insurance is a real company (https://www.starhealth.in). The policies, wordings, products, claims, people, interviews, circulars and numbers in this case are a realistic simulation built for teaching and do not represent Star Health's actual products, data, staff or customers. Product names and UINs are fictional.*

A large Indian health insurer wants "a GenAI assistant that answers any policy question for customers, hospitals and our claims team, and cuts contact-centre cost and claim turnaround time by 40%", and does not know how. Learners receive a raw, messy client **data room** (policy wordings, regulator circulars, an internal knowledge base, query and claims logs, interviews) and must **find the real problem** before they design anything: Discover, Diagnose, Architect, Solutionise.

Everything in the repo is a simulation. All people, hospitals, vendors, policies, claims, incidents, circulars and numbers are invented for teaching, and every identifier (policy, member, claim, pre-authorisation, grievance, ombudsman, UIN, Aadhaar-like number, phone) is deliberately fake.

> **Status:** Phase 1 (data room and problem statement). The trainer Claude Doc, the answer key and the reference solution code are separate later phases.

## Layout
```
Case.md                the learner-facing brief (client's framing + data room index)
data-room/             the raw client material learners work from
  00_README_from_client.md   cover note: read this first
  corpus/                policy wordings (md, pdf, docx), riders and endorsements, circulars,
                         internal KB export, website FAQs, document registry
  data/                  query log, claims extract, policies, grievances, KB search log, CSAT, roster, cost sheet, network
  integrations/          policy-admin API (OpenAPI) and claims DB schema
  org/                   org chart and stakeholder notes
  process/               claims SOP, query-handling SOP, circular rollout process, TAT/SLA excerpt
  transcripts/           nine auto-transcribed discovery calls
  vendor_pilot/          vendor invoice, post-mortem, pilot transcripts sample
  security/              incident report SEC-2026-08
  comms/                 Slack export and an email thread with the CEO
generator/generate.py  seeded generator for every machine-generated data file
trainer/               TRAINER ONLY: the case spec, research notes and answer key
```

## For students
1. Read `Case.md`, then `data-room/00_README_from_client.md`.
2. Work through the four phases. Do **not** open `trainer/`.
3. The data is intentionally imperfect. Clean it yourself and document your assumptions.
4. All money in the pack is in USD. A rupee figure appears only next to a statutory number, as "USD X (₹Y)".
