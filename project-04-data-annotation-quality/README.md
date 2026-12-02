# Project 4: AI Data Annotation and Quality Assessment

## Key findings
- Round 1 (20 messages, two humans): 100% agreement, Cohen's kappa 1.00. Round 2 (40 harder messages, one human and Claude): 95% agreement, kappa 0.93. Round 3 (24 messages, guidelines v2, three annotators): 100% agreement, Fleiss' kappa 1.00.
- The rounds are not like for like. They used different messages and different second annotators.
- Rounds 1 and 2 found gaps in my guidelines: praise plus a question (message 17), a bare thank-you (message 23), and a problem followed by praise (messages 18 and 37). I wrote guidelines v2 to fix them and tested it in round 3.
- In round 3, Claude's labels changed on 2 of 24 messages between v1 and v2, both on the rule 3 gap, and on none of the 14 control messages. That is what the rule change was meant to do.
- Round 3's perfect agreement is a ceiling effect, not proof that v2 is better. I wrote the messages to fit the rules, and no human labelled under v1 for comparison.
- High agreement shows consistency, not correctness.

## Objectives
- Write annotation guidelines that two or more people can apply in the same way.
- Label a dataset, then measure how often annotators agree, including with a standard statistic (kappa).
- Find where the guidelines are weak, change them, and test the change, and report the limits honestly.

## Problem statement
AI systems learn from labelled data. If annotators label the same item differently, the training data is inconsistent and the model learns from noise. Teams need written guidelines and a way to measure whether people follow them in the same way.

## Methodology

### Round 1 (20 messages, 2 human annotators)
1. I chose a labelling task: sort short customer messages into Complaint, Question, Praise or Other.
2. I wrote annotation guidelines (version 1) with a definition and examples for each label, and six rules for hard cases (see annotation-guidelines.md).
3. I prepared 20 synthetic messages, including some designed to be hard: sarcasm, mixed feelings, and a problem together with a question (see messages.md).
4. I labelled all 20 alone, using only the guidelines (see labels-annotator-1.md).
5. A friend labelled the same 20 alone, without seeing my labels (see labels-annotator-2.md).
6. I compared the two sets row by row and looked at the cases where the guidelines may be weak (see quality-report.md).

### Round 2 (40 harder messages, 1 human and 1 AI annotator)
1. I kept the guidelines at version 1, unchanged, so that round 2 tests the same rules on harder messages.
2. I prepared 40 new synthetic messages: sarcasm, Pidgin, mixed feelings, a polite opening followed by a problem, plain statements, requests, and a feature request that fits no label (see round-2/messages-round-2.md).
3. I labelled all 40 alone, in the terminal, with a small Python script that shows one message at a time (label_cli.py). I did not record the time taken.
4. Claude, an AI assistant, labelled the same 40 in a chat session and wrote a note on every borderline call (see round-2/labels-annotator-claude.csv). That chat also held project context, including my round 1 analysis, so Claude was not working from the guidelines alone. Its note on message 37 refers to round 1.
5. I labelled my copy before opening Claude's labels, and I did not change any label after seeing the results.
6. I calculated raw agreement and Cohen's kappa with analyze_agreement.py, then studied the disagreements and the borderline messages (see round-2/quality-report-round-2.md).

### Round 3 (24 messages, guidelines v2, 3 annotators)
1. I wrote guidelines version 2 from the gaps found in rounds 1 and 2. Rule 3 now says that a message reporting something that went wrong is a Complaint, even if it was fixed or the praise comes last. Rule 7 covers praise plus a question. Rule 8 covers a thank-you with nothing positive in it (see annotation-guidelines-v2.md).
2. Claude drafted 24 synthetic messages and I reviewed them. 10 were built around the new rules, and 14 were controls where v2 should change nothing (see round-3/messages-round-3.md).
3. Before labelling, I wrote down an intended label for each message from my own reading of the v2 rules (round-3/intended-labels.csv). I did not open it until the analysis had run.
4. Three annotators labelled alone: I did (labels-me.csv), a friend (labels-friend.csv), and Claude, in a new chat that held only the v2 guidelines and the messages (labels-claude.csv). The friend reported labelling alone from the guidelines, and I could not observe the process.
5. Claude also labelled the same messages under the v1 guidelines in another new chat (labels-claude-v1.csv), to see which labels changed.
6. I ran analyze_agreement.py, which calculates Fleiss' kappa and pairwise Cohen's kappa, compares each annotator with the intended labels, and lists the v1 to v2 label changes (see round-3/results-round-3.md and round-3/quality-report-round-3.md).

## Evaluation criteria
- Agreement: the number of messages with the same label from all annotators, divided by the number of messages.
- Kappa: agreement corrected for the agreement expected by chance (Cohen's kappa for two annotators, Fleiss' kappa for three).
- Guideline weaknesses: messages where the rules conflict or do not cover the case.
- Match with the intended label: a consistency check on the rules, not proof of a correct label.

## Results
| Round | Messages | Annotators | All labels match | Kappa |
|---|---|---|---|---|
| 1 | 20 | 2 humans (me and a friend) | 20 of 20 (100%) | 1.00 (Cohen) |
| 2 | 40 | 1 human (me) and 1 AI (Claude) | 38 of 40 (95%) | 0.93 (Cohen) |
| 3 | 24 | me, a friend, and Claude (new chat) | 24 of 24 (100%) | 1.00 (Fleiss) |

The rounds are not like for like: different messages, different second annotators, and different guidelines (v1 in rounds 1 and 2, v2 in round 3). A kappa of 1.00 means there was no disagreement, and on small sets it says little beyond that.

Round 2 label counts:

| Annotator | Complaint | Question | Praise | Other |
|---|---|---|---|---|
| Me | 19 | 4 | 8 | 9 |
| Claude (AI) | 19 | 5 | 6 | 10 |

Round 3: all three annotators had the same counts (Complaint 8, Question 5, Praise 5, Other 6) and all matched the intended labels on 24 of 24. Claude's labels under v1 and v2 differed on 2 of 24 messages (#2 and #3, both rule 3) and on none of the 14 controls.

## Findings
- In round 2 the two annotators disagreed on only two messages. Message 17 ("Thank you for resolving my issue. By the way, do you sell gift cards?") has praise plus a question, and rule 3 only covers praise plus a complaint. Message 23 ("Received. Thanks.") is a bare thank-you, and the Praise definition does not say whether that counts.
- Sarcasm, Pidgin and a feature request caused no disagreement in round 2. I expected them to be the hardest cases, so I did not add rules for them without evidence.
- The rule 3 weakness from round 1 appeared again in round 2 (message 37: "I was charged twice, but your agent refunded me quickly. Thank you."). Both annotators chose Praise because the praise comes last, but the double charge is a problem the shop should know about.
- In its notes, Claude flagged 9 other messages as borderline in round 2, and I gave the same label on all of them. I have not decided whether those shared labels are correct.
- In round 3, version 2 produced identical labels from three annotators. Claude's v1 labels already matched v2 on 8 of the 10 messages built around the new rules, so the rule that changed its behaviour was rule 3.
- The round 3 result is a ceiling effect. The messages were written to fit the rules, so perfect agreement was likely. It shows the rules can be applied consistently, not that they work on real, messy messages.
- High agreement shows consistency, not correctness. The intended labels are my own reading of my own rules.
- Everyone followed rule 3 on message 3 ("I was charged twice, but the refund came the same day. Great service.") and labelled it Complaint. Many readers would call it Praise, so whether the rule is right for a business is a separate question that this test did not ask.

## Files in this project
- annotation-guidelines.md: the labels, examples and rules (version 1).
- annotation-guidelines-v2.md: version 2, with rules 3, 7 and 8 changed or added.
- messages.md, labels-annotator-1.md, labels-annotator-2.md, quality-report.md: round 1.
- round-2/messages-round-2.md, labelling-sheet.csv, label_cli.py, labels-annotator-1.csv, labels-annotator-claude.csv, analyze_agreement.py, results-round-2.md, quality-report-round-2.md: round 2.
- round-3/messages-round-3.md, labelling-sheet.csv, intended-labels.csv, label_cli.py, labels-me.csv, labels-friend.csv, labels-claude.csv, labels-claude-v1.csv, analyze_agreement.py, results-round-3.md, quality-report-round-3.md: round 3.
- round-3/claude-fresh-chat-prompt-v2.md and claude-fresh-chat-prompt-v1-OPTIONAL.md: the text I pasted into the new chats.

## Revisions
**1 December 2026.** I corrected the round 2 description of how Claude labelled (it had project context), replaced an unfinished timing placeholder with "not recorded", added the round 1 kappa (1.00), added a note that the rounds are not like for like, and added a note that the shared labels on borderline messages have not been checked for correctness. The original numbers did not change.

**2 December 2026.** Added guidelines version 2 and round 3, which closes the loop that rounds 1 and 2 opened.

## Honest status
- All messages are synthetic examples written for practice. No real customer data was used. This is not client work.
- The first draft of the guidelines, the round 2 and round 3 messages, and the Python scripts were drafted with AI help (Claude). I ran the scripts, labelled the messages myself, and checked the results.
- Claude was also an annotator, in round 2 (with project context) and in round 3 (in a new chat with only the guidelines and messages). In both rounds it is the same model family that helped draft the material, so it is not independent.
- The friend in round 3 reported labelling alone from the guidelines. I could not observe the process.
- Complete. Round 3 closes the loop on the weaknesses from rounds 1 and 2, but it does not show that v2 beats v1 for humans.

## Limitations
- 20, 40 and 24 messages, with only two or three annotators each time.
- I wrote the guidelines and chose the messages, so the tests are easier than real data. Round 3 messages were written to fit the v2 rules.
- Agreement was at the maximum in round 3, so it cannot tell a good set of rules from a very good one.
- No human labelled the same messages under v1 and v2, so the improvement for humans is untested.
- No one has decided which labels are correct. Agreement is not the same as accuracy.

## Next steps
- Test v2 on messages written by someone who has not seen the rules, including messy, natural ones.
- Use at least three human annotators, and have a third person decide the correct label for disputed messages.
- Compare v1 and v2 with the same people, in different orders.
