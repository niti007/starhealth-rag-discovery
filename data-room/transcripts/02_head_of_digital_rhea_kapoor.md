*Simulated teaching material — Star Health is a real company, but this document, its people and data are fictional. See README.md.*

# Discovery Call 2: Rhea Kapoor, Head of Digital

*Recorded on Microsoft Teams, 7 Oct 2026, 15:30 IST. Auto-transcribed, lightly cleaned. Duration 44 min. Interviewer = you (FDE).*

**[00:00:08] Rhea:** Hi! Sorry, I'm on the second floor in the glass room, the AC is loud. Can you hear me?

**[00:00:16] Interviewer:** Clearly. Thanks for making time. Could you tell me how you see the project?

**[00:00:24] Rhea:** Sure. So there are three pieces on my roadmap. One, the assistant itself, the text one, for the web, the app and WhatsApp. Two, a voice bot for the contact centre, because honestly that's where the volume is. Three, we fine-tune a model on our wordings so it actually knows our products. All ten products, every version. Vikram wants it by Q1.

**[00:00:58] Interviewer:** Why fine-tuning?

**[00:01:03] Rhea:** Because the pilot taught us that a general model doesn't know insurance-speak. It doesn't know what a proportionate deduction is, it doesn't know what moratorium means in our context. If we train it on our wordings, it'll have them in its head. Then it doesn't need to look anything up, so no retrieval errors, no chunking drama. Cleaner.

**[00:01:31] Interviewer:** How would the model know when a wording changes?

**[00:01:37] Rhea:** We'd retrain. Quarterly, maybe. The vendor said they can do a retrain in a week.

**[00:01:46] Interviewer:** And if a circular changes a waiting period for existing policies, between retrains?

**[00:01:54] Rhea:** Then... we put a note in the prompt. A system prompt override. I mean, it's a solvable engineering problem. Don't you think?

**[00:02:07] Interviewer:** Which version of a wording does it learn? A customer on the earlier version, a customer on the latest version.

**[00:02:15] Rhea:** Both. It learns all versions. *(pause)* And then, hmm, then it has to know which one the customer is on. That's an input. We pass the policy number.

**[00:02:30] Interviewer:** Pass it from where?

**[00:02:35] Rhea:** From whoever asks. The customer would say it. Or the agent. I haven't designed that part.

**[00:02:44] Interviewer:** Fair. Let's talk about the pilot. You wrote the post-mortem. What went wrong?

**[00:02:52] Rhea:** The model. DocuChat used a small model to keep their cost down, and it hallucinated. The cataract one is the famous example. A hospital coordinator asked about the cataract waiting period on Everyday Health Shield, V2, and it said "no waiting period applies". Which is wrong, it's twenty-four months. A better model wouldn't make that mistake. That's in the post-mortem, we're clear on it.

**[00:03:24] Interviewer:** Did anyone look at what the pilot actually retrieved for that question?

**[00:03:30] Rhea:** The vendor's engineer said it "read the right document". They showed me a screen with a green tick on all the ingested files. Ninety-something documents, all green. I took that as, the ingestion was fine, so the problem is downstream.

**[00:03:52] Interviewer:** Did the green tick say anything about tables?

**[00:03:58] Rhea:** I don't think it said anything. It said "ingested". Is there a difference?

**[00:04:05] Interviewer:** That's what I'd like to find out. What was in the pilot, in terms of volume and users?

**[00:04:13] Rhea:** Three thousand one hundred answers, March to May. About sixty agents from the contact centre and a group of coordinators from the provider helpdesk. They could ask free-form questions and it would answer. Invoice was eighty-four thousand dollars all-in. Mohit, the vendor account guy, said the premium model tier would have been extra and that we didn't sign for it. I'm not convinced it would have helped, to be fair, but he said so.

**[00:04:48] Interviewer:** Wait, you said a bigger model would fix it, and also that you weren't convinced the premium tier would help?

**[00:04:56] Rhea:** *(laughs)* That is a fair catch. I think the premium tier was still not big enough. I mean the biggest, the frontier one. Vikram agrees.

**[00:05:10] Interviewer:** How are the PDFs organised today? Which version does the pilot see?

**[00:05:17] Rhea:** We gave them the shared policy folder. Whatever was current. The latest wordings, and the older ones were in an archive subfolder, I think they took everything.

**[00:05:33] Interviewer:** So both versions of Everyday Health Shield were in the index?

**[00:05:38] Rhea:** Probably. Hmm. I'd have to check. I think so.

**[00:05:46] Interviewer:** And the pilot answer didn't say which version it used?

**[00:05:52] Rhea:** No. It cited the file name. Sometimes. It cited "EHS wording".

**[00:06:02] Interviewer:** Let me ask about the voice bot. What's the case for it?

**[00:06:09] Rhea:** Customers prefer talking, especially older customers, and the cost is in the calls. Four thousand something call-centre contacts in the Q3 sample alone. If the voice bot deflects thirty percent of those, it pays for itself.

**[00:06:30] Interviewer:** Do you know what those calls are about?

**[00:06:35] Rhea:** Coverage, claims, renewals. The breakdown is on Naveen's dashboard, I don't have it in my head. Coverage questions are the biggest. So that's perfect for voice, no? "Is cataract covered", "what's my room limit".

**[00:06:55] Interviewer:** If the voice bot answered "what's my room limit" wrongly, what happens?

**[00:07:02] Rhea:** It would need to be accurate, of course. That's why I want fine-tuning plus the biggest model.

**[00:07:08] Interviewer:** Take a real query, Q-26-121560. "Does my Heart Secure V2 with the OPD rider cover an angioplasty stent at a non-network hospital in Madurai?" What would the fine-tuned model need to answer that?

**[00:07:20] Rhea:** It would know Heart Secure. It would know the OPD rider. So it... *(pause)* it would need to know the Madurai hospital is not in the network. That is not in a wording. That changes every week. And whether the customer actually has the rider, I suppose. Hmm. That is more than the model knowing things.

**[00:07:12] Interviewer:** What would you want to measure to know it's working?

**[00:07:18] Rhea:** Containment. The percent of conversations that don't reach an agent. The vendor dashboard had that, ninety-one percent accuracy, and containment around forty. We would set a target of fifty.

**[00:07:36] Interviewer:** And how does Claims or Quality measure accuracy?

**[00:07:42] Rhea:** I don't know. I think they sample. I don't think anyone has compared.

**[00:07:50] Interviewer:** Did anyone compare the vendor's ninety-one percent to a human review?

**[00:07:56] Rhea:** Claims did a sample after we stopped. It was lower. I'd have to look at the numbers.

**[00:08:06] Interviewer:** Let me move to data. When the vendor stopped, what happened to the conversation logs?

**[00:08:13] Rhea:** They said they would delete them. In August I asked them to send me an export for the post-mortem, to build a test set. They did. A large JSON file.

**[00:08:28] Interviewer:** Was the export complete from March?

**[00:08:33] Rhea:** From the end of March. Why? *(pause)* Oh. Meenakshi's team called me about that. I'd rather she explain. I'm not a lawyer.

**[00:08:48] Interviewer:** Okay. Back to the architecture. Who owns the knowledge the assistant would answer from?

**[00:08:56] Rhea:** Product owns wordings. Sunita owns the KB. There's a registry, a spreadsheet, that Pooja keeps. It's the source of truth for what's current.

**[00:09:10] Interviewer:** Is it complete?

**[00:09:15] Rhea:** It should be. Arjun says so.

**[00:09:22] Interviewer:** If I found that some documents there lack effective dates, would that surprise you?

**[00:09:29] Rhea:** Yes. I mean, it would surprise me, not that I'd be shocked. Everything is manual here. Can I ask, are you saying fine-tuning is wrong?

**[00:09:44] Interviewer:** I'm saying I'd like to test it against the data before I say anything. What would change your mind?

**[00:09:52] Rhea:** If I saw that the wrong answers were something a bigger model or a fine-tune wouldn't fix. Then I'd listen. I'm a data person, I can be persuaded. Send me what you find. Don't send me a deck of a hundred slides.

*[Excerpt ends.]*
