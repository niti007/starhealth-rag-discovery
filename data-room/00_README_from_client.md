# Star Health: Policy Desk Data Room

*Star Health and Allied Insurance is a real company (https://www.starhealth.in). The policies, wordings, products, claims, people, interviews, circulars and numbers in this case are a realistic simulation built for teaching and do not represent Star Health's actual products, data, staff or customers. Product names and UINs are fictional.*

Hi,

Thanks for taking this on. Vikram asked me to pull together "everything" so you can see how the Policy Desk works today. I have tried to be complete, but it was assembled in a hurry from many systems and many people, so expect rough edges. Please don't assume any of it has been cleaned.

## What we want
Leadership wants **a GenAI assistant that answers any policy question for customers, hospitals and our claims team, and cuts contact-centre cost and claim turnaround time by 40%.** Nobody here has built something like this, and we tried a vendor pilot earlier this year that we stopped. We are not sure what we should be asking for. We would like your recommendation.

## Things you should know about the data
- The query log and the claims extract cover **Q3 2026 (1 July to 30 September)** for the Policy Desk. The query log is a **stratified sample** (about 1.2%) drawn by MIS across the channels; full contact-centre volume is about 216,800 queries a month, and it is not in the extract. The cost sheet has the company-wide monthly numbers. Each channel (call centre, WhatsApp, hospital desk, email) comes from a different system, so **each has different fields**; I merged what I could.
- **Timestamps are mixed.** Some systems store IST, some UTC, some epoch milliseconds, and some are saved with no timezone at all. I believe the naive ones are IST, but nobody has confirmed that.
- **Intent and category labels** are picked from a dropdown by some people and typed by others. You will see several spellings of the same thing ("room rent", "Room-Rent", "RR limit"). A number of queries also appear **twice**: the export script, and customers who message again on WhatsApp within minutes.
- **`agent_answer` is sometimes blank**, and we don't know why. **`product_version` is blank in many query rows**: agents are supposed to record it, and in practice they don't. The `qa_audit` field is filled only for the sample that the Quality team audited.
- `policies.csv` carries the wording version for each policy. `claims_extract.csv` carries the `wording_version_applied` that the processor recorded. They should agree. I would not bet on it.
- Customers paste all sorts of things into WhatsApp and email: diagnoses, member numbers, ID numbers. We did **not** scrub them. Please treat the data as confidential and do not copy it to any public service. (All values in this pack are synthetic, but handle them as if real.)
- The **KB export is "as is"**: the Confluence export that Sunita's team could produce, including drafts, old articles and some that look like copies of each other. Many articles have no product or version on them.
- The **document registry is maintained by hand** in a spreadsheet. Some effective dates are missing, a few "superseded by" entries are wrong, and some PDFs are flagged as having tables when nobody has checked. One endorsement (END-0019) is a **scanned image**, and the wording PDFs have tables that copy-and-paste does not handle well.
- The SOPs in `process/` are our official documents. I can't promise they describe what happens day to day.
- The interview transcripts were auto-transcribed; speaker attribution is mostly right. People were candid, and some of them disagree with each other.

## What's in the folder
See `Case.md` in the repo root for the full index. Each file's header or neighbouring document explains where it came from.

## Who to ask
Naveen Kumar (Customer Service MIS) for data questions; my office for interview scheduling. We would rather you ask than guess.

Thanks again,
Lakshmi Venkatesh
Chief of Staff to the CEO
