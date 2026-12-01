# Quality Assessment, Round 2: Human and AI Annotator, Guidelines v1

## Setup
- Task: label 40 synthetic customer messages as Complaint, Question, Praise or Other.
- Guidelines: annotation-guidelines.md (version 1, unchanged from round 1).
- Messages: messages-round-2.md. Drafted with AI help and reviewed by me. They include sarcasm, Pidgin, mixed feelings, polite openings followed by problems, plain statements and feature requests.
- Annotator 1: me. I labelled alone, using only the guidelines. Time taken: not recorded.
- Annotator 2: Claude, an AI assistant. It labelled in a chat session and wrote a note on every borderline call. That chat also held project context, including my round 1 analysis, so Claude was not working from the guidelines alone. Its note on message 37 refers to round 1. Claude also drafted the messages, so it was not a blind annotator.
- Annotator 2 in round 1 was a friend (a human). In round 2 it is Claude. They are different annotators, so the rounds are not like for like.
- I labelled my copy before opening Claude's labels, and I did not change any label after seeing the results.
- The labels and the agreement figures below come from analyze_agreement.py (results-round-2.md). A third annotator was planned but has not labelled yet, so Fleiss' kappa was not calculated.

## Results
- Both annotators gave the same label: 38 of 40 messages (95%).
- Cohen's kappa: 0.93 (almost perfect on the Landis and Koch bands).

| Annotator | Complaint | Question | Praise | Other |
|---|---|---|---|---|
| Annotator 1 (me) | 19 | 4 | 8 | 9 |
| Annotator 2 (Claude) | 19 | 5 | 6 | 10 |

- Round 1 comparison: round 1 had 20 messages, 2 human annotators and 100% raw agreement (Cohen's kappa 1.00). Round 2 has 40 messages written to be harder, one human and one AI annotator, and 95% raw agreement. The rounds are not like for like.

## Where the guidelines failed
1. **Message 17** ("Thank you for resolving my issue. By the way, do you sell gift cards?"). Annotator 1: Praise. Annotator 2: Question. Why it split: rule 3 only covers praise plus complaint, so no rule says what to do with praise plus a question. Annotator 1 noted "appreciating problem solved and asking questions". Annotator 2 used rule 1 (the main want is the question) and noted that Praise is also defensible.
2. **Message 23** ("Received. Thanks."). Annotator 1: Praise. Annotator 2: Other. Why it split: the customer is polite but says nothing positive about the product or service. The Praise definition ("says something positive about the product or service") does not say whether a bare thank-you counts.

## Borderline messages where we agreed
In its notes, Annotator 2 flagged 9 other messages as borderline (4, 11, 12, 19, 29, 30, 37, 38 and 39). Annotator 1 gave the same label on all 9. This may mean the rules are clear enough, or that we read them in the same way. One of them still shows a real weakness:
- **Message 37** ("I was charged twice, but your agent refunded me quickly. Thank you."). Both labels are Praise, by rule 3. This is the same weakness as message 18 in round 1: a problem the shop should know about is labelled Praise because the praise comes last.

I have not decided whether the shared labels on these 9 messages are correct. For example, messages 4 (a question about a higher delivery fee) and 19 (a question about a conflicting return policy) were both labelled Complaint, and a different reader might label them Question. A later step is to have a third person decide which label is right for each disputed or borderline message.

## What did not cause disagreement
- Sarcasm (messages 10 and 32), Pidgin (messages 1 and 22) and a feature request (message 6) all got the same label from both annotators.
- I expected these to be the hardest cases, and they were not, so I will not add rules for them without evidence.

## What this number does and does not show
- It shows that a human and an AI annotator, using only the written v1 rules, reached the same labels on 38 of 40 messages, including messages written to be hard. (Claude had extra project context, see Setup.)
- It does not show that the labels are correct. Two annotators can agree on a wrong label.
- It is not an independent check. Claude wrote the messages and had project context, and I wrote the first draft of the guidelines and know where they were weak in round 1.
- At 95% there is very little room to show an improvement, so a v2 test needs new messages built around the gaps above and at least one more human annotator.
- 40 messages and 2 annotators is a small sample, and kappa is unstable when raw agreement is this high.

## Proposed changes for version 2 (not tested)
1. Praise plus a question: label Question when the question needs a reply from the shop (message 17).
2. A thank-you or acknowledgement with no positive statement about the product or service: label Other (message 23).
3. Change rule 3 (also proposed after round 1): if a message reports a problem the shop must act on, label it Complaint, whatever order the parts come in (message 37).

I have not applied these changes. Version 2 needs new messages and at least one more human annotator before I can say whether it improves agreement.

## Limitations
- All messages are synthetic. No real customer data was used.
- The messages and the first draft of the guidelines were drafted with AI help.
- One human annotator (the project author) and one AI annotator, one round, 40 messages.
- The AI annotator wrote the messages and had project context, so it was not blind to how they were designed.
- Annotator 1 was not trained and is the author of the guidelines.

## Revision (1 December 2026)
- Corrected the description of how Claude labelled: it had project context, so it did not use only the guidelines.
- Replaced an unfinished timing placeholder with "not recorded".
- Added the round 1 kappa (1.00) and a note that the rounds are not like for like.
- Added a note that the shared labels on borderline messages have not been checked for correctness.
- The labels, counts and agreement figures did not change.
