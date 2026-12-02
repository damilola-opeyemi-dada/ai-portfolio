# Quality Assessment, Round 3: Guidelines v2, Three Annotators

## Setup
- Task: label 24 synthetic customer messages as Complaint, Question, Praise or Other.
- Guidelines: annotation-guidelines-v2.md. Version 2 changes rule 3 and adds rules 7 and 8. The changes come from the gaps found in rounds 1 and 2 (messages 17, 23 and 37 in round 2, and message 18 in round 1).
- Messages: messages-round-3.md. Drafted by Claude (an AI assistant) and reviewed by me. 10 messages were built around the new rules ("v2-target") and 14 were controls, where version 2 should change nothing.
- Intended labels: intended-labels.csv. I wrote them before any labelling, from my own reading of the v2 rules. I did not open the file until the analysis had run.
- Annotator "me": I labelled alone in the terminal (label_cli.py), using only the v2 guidelines.
- Annotator "friend": a friend, who reported labelling alone from the guidelines. I could not observe the process.
- Annotator "claude": Claude, in a new chat that contained only the v2 guidelines and the 24 messages. It had no project context.
- Claude also labelled the same messages under the v1 guidelines, in a separate new chat (labels-claude-v1.csv), to see which of its labels changed.
- Figures come from analyze_agreement.py (results-round-3.md).

## Results
- All three annotators gave the same label on 24 of 24 messages (100%).
- Fleiss' kappa: 1.00. Every pair had Cohen's kappa 1.00.
- Every annotator matched my intended label on 24 of 24 messages (10 of 10 v2-target, 14 of 14 control).
- Label counts were identical for all three annotators: Complaint 8, Question 5, Praise 5, Other 6.

| Message type | Messages | All annotators agree |
|---|---|---|
| v2-target | 10 | 10 of 10 |
| control | 14 | 14 of 14 |

### Claude under v1 and under v2
Claude changed its label on 2 of 24 messages when the guidelines changed from v1 to v2, and changed none of the 14 control messages.

| # | Message | v1 label | v2 label |
|---|---|---|---|
| 2 | The delivery went wrong at first, but your agent fixed it quickly. Thank you. | Praise | Complaint |
| 3 | I was charged twice, but the refund came the same day. Great service. | Praise | Complaint |

Both changes come from rule 3: a message that reports something that went wrong is a Complaint, even if the problem has been fixed and the praise comes last. This is the weakness from round 1 (message 18) and round 2 (message 37).

On the other 8 messages built around the new rules (the praise plus a question cases for rule 7, and the bare thank-yous for rule 8), Claude's v1 labels already matched the v2 intended labels. So for Claude, rules 7 and 8 made the written rules match what it already did. In round 2, the disagreements on messages 17 and 23 were between me and Claude, and under v2 I followed the same labels. That fits the idea that the new rules helped me, but this test cannot show it.

## What this result does and does not show
**It shows:**
- Three annotators, using the written v2 rules, gave identical labels on 24 messages, including 10 built around the rules that failed in rounds 1 and 2.
- Version 2 changed Claude's labels where it was meant to (rule 3) and nowhere else.
- The rules can be followed consistently.

**It does not show:**
- **That version 2 is better than version 1 for humans.** I have no version 1 labels from any human on these messages.
- **That the rules work on real messages.** I (with Claude's help) wrote the messages to fit the rules, and the same person wrote the rules. A kappa of 1.00 on easy, rule-shaped messages is a ceiling effect. It leaves no room to find new weaknesses.
- **That the labels are correct.** The intended labels are my own reading of my own rules. Matching them checks consistency, not correctness.
- **That the rule 3 decision is right for a business.** Everyone followed the rule on message 3 ("I was charged twice, but the refund came the same day. Great service."), but many readers would call it Praise. The result shows the rule can be applied, not that it matches what a shop wants.

## Limitations
- All messages are synthetic. No real customer data was used.
- The messages were drafted by Claude, and the guidelines and intended labels were drafted with AI help. Claude was also an annotator, in a new chat, but it is the same model family, so it is not independent.
- One human labelled alone (me). The friend's process was reported to me and I could not check it.
- 24 messages and three annotators is a small sample.
- Agreement is at the maximum, so this round cannot discriminate between a good and a very good set of rules.

## What would make a stronger test
- Messages written by someone who has not seen the rules, including messy ones such as a mix of Pidgin, sarcasm, praise and a question in one message.
- At least three human annotators, trained only by the guidelines.
- Labelling a set under v1 and v2 by the same people, in different orders, to measure the change.
- A third person deciding the correct label for the disputed messages.
