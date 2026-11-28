*Simulated teaching material — Star Health is a real company, but this document, its people and data are fictional. See README.md.*

# Post-mortem: DocuChat Assist Pilot (March-May 2026)

*Simulated for teaching. DocuChat AI Pvt Ltd is a fictional vendor.*

**Author:** Rhea Kapoor (Head of Digital), reviewed by Deepika Raman (Head of Contact Centre)  |  **Status:** circulated to leadership 11 June 2026; addendum on data handling added 18 August 2026

## Summary
Star Health ran a managed "chat with our PDFs" pilot from 30 March to 28 May 2026 for **60 contact-centre agents, 20 provider-helpdesk coordinators and a small group of network-hospital insurance desks** (the hospital desks used a link on the provider portal). The assistant answered **3,100 questions** about policy terms. We stopped the pilot on 28 May 2026 after a hospital coordinator reported that a patient had been told cataract surgery had no waiting period (pilot record **PLT-0457**). The vendor's dashboard reported 91% answer accuracy and about 40% containment. Our own review found it was not safe to extend. **The root cause was the model:** the vendor's cost-optimised model hallucinated an answer that was not in our documents. Our next attempt needs a larger model and, ideally, one fine-tuned on our wordings.

## What happened
1. **Setup.** The vendor ingested the product wordings from the shared policy drive on 27 February (all folders, current and archived) and pointed the assistant at them. Its ingestion screen showed a green tick against every file. There was **no re-sync job**: new or changed documents would be added "on request". Nobody on our side checked what the ingested text looked like.
2. **Wrong answers.** On 17 April a coordinator on the insurance desk of Sunrise Multispeciality Hospital (Coimbatore) asked, "cataract waiting period on Everyday Health Shield V2?" The assistant answered "No waiting period applies" (**PLT-0457**). The wording says 24 months. The coordinator counselled a 68-year-old patient accordingly, the pre-authorisation was rejected on medical review, and the family complained. He raised it with our provider helpdesk manager on 26 May. In a Claims sample of 200 answers, 41 had a material error, mostly on waiting periods, sub-limits and room rent. The vendor's engineer told us the assistant "read the right document", and that the answer was a **hallucination from its small base model**. The vendor offered a larger model for an additional fee. We concluded that the model was the cause.
3. **Latency.** Typical response time was 4 to 6 seconds. During the week of 18 May, when the pilot was extended to the helpdesk, the 95th percentile rose to 17 seconds and 5% of sessions timed out. Agents went back to searching PDFs.
4. **Handoff.** The assistant had no handoff. Where it said "I am not sure" (rarely) it did not create a ticket or pass the conversation to an agent, so the user had to start again.
5. **No access to customer data.** The assistant could not see which product or wording version a customer was on. It answered every question from "the documents", and did not ask. Where a customer asked about a claim or a pre-authorisation status, it said it could not help.
6. **Cost.** The platform fee was predictable. In May a "premium model uplift" of USD 16,000 was applied automatically at peak usage; no cap existed in the contract. Total pilot cost was **USD 84,000** for March to May (see `invoice_docuchat_ai_2026.md`).
7. **Data handling.** Agents were told to ask policy questions only. The sub-processor list included a region outside India. The Compliance Officer reviewed the contract after signature, not before. **Addendum (18 August):** a pilot conversation export requested for this review contained a pasted WhatsApp transcript with health information; see incident SEC-2026-08.

## What was measured
| Metric | Vendor dashboard | Star Health review |
|---|---|---|
| Answer accuracy | 91% | 79.5% (41 of 200 sampled answers had a material error) |
| Containment ("answered without a human") | about 40% | "Not comparable": agents re-asked the same question in a second channel in about half of these sessions |
| Median response time | 3.8 s | 4.4 s outside the 18-28 May peak |
| Wrong-fact rate on hospital-desk questions | not reported | not separately measured |
| Answers carrying a source document name | 100% | The file name was shown. The wording version was shown in none of the sampled answers. |

## Decision
Pilot terminated on 28 May 2026; the contract was not renewed. Digital will bring a revised proposal to the Executive Committee: a **larger, premium-tier model**, a vendor with a re-sync commitment, and a model fine-tuned on our wordings. The CFO has asked that any future proposal come with a monthly spend cap.
