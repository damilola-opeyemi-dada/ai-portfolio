# Project 4: AI Data Annotation and Quality Assessment

## Key findings
- In round 1, two human annotators gave the same label on all 20 messages (Cohen's kappa 1.00). In round 2, with 40 harder messages and an AI second annotator, they matched on 38 of 40 (95%, Cohen's kappa 0.93).
- The two rounds are not like for like. They used different messages, and the second annotator was a friend in round 1 and Claude in round 2.
- Agreement was highest on sarcasm, Pidgin and a feature request, which I expected to be hard. The disagreements came from two gaps in my guidelines: praise plus a question (message 17) and a bare thank-you (message 23).
- A weakness in rule 3 appeared in both rounds. A message that reports a problem followed by praise is labelled Praise, even though the shop should act on the problem.
- High agreement shows consistency, not correctness. Round 2 is not an independent check (see Limitations).

## Objectives
- Write annotation guidelines that two people can apply in the same way.
- Label a dataset, then measure how often two annotators agree, including with a standard statistic (Cohen's kappa).
- Find where the guidelines are weak, and report the limits of the result honestly.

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

## Evaluation criteria
- Agreement: the number of messages with the same label from both annotators, divided by the number of messages.
- Cohen's kappa: agreement corrected for the agreement expected by chance.
- Guideline weaknesses: messages where the rules conflict or do not cover the case.

## Results
| Round | Messages | Annotators | Matching labels | Cohen's kappa |
|---|---|---|---|---|
| 1 | 20 | 2 humans (me and a friend) | 20 of 20 (100%) | 1.00 |
| 2 | 40 | 1 human (me) and 1 AI (Claude) | 38 of 40 (95%) | 0.93 |

The rounds are not like for like: different messages, a different second annotator, and round 2 was written to be harder. A kappa of 1.00 on 20 messages with perfect agreement says little beyond "no disagreement".

Round 2 label counts:

| Annotator | Complaint | Question | Praise | Other |
|---|---|---|---|---|
| Me | 19 | 4 | 8 | 9 |
| Claude (AI) | 19 | 5 | 6 | 10 |

## Findings
- In round 2 the two annotators disagreed on only two messages. Message 17 ("Thank you for resolving my issue. By the way, do you sell gift cards?") has praise plus a question, and rule 3 only covers praise plus a complaint. Message 23 ("Received. Thanks.") is a bare thank-you, and the Praise definition does not say whether that counts.
- Sarcasm, Pidgin and a feature request caused no disagreement. I expected them to be the hardest cases, so I am not adding rules for them without evidence.
- The rule 3 weakness from round 1 appeared again. In message 37 ("I was charged twice, but your agent refunded me quickly. Thank you."), both annotators chose Praise because the praise comes last, but the double charge is a problem the shop should know about.
- In its notes, Claude flagged 9 other messages as borderline, and I gave the same label on all of them. I have not decided whether those shared labels are correct. Agreement does not show that.
- High agreement shows consistency, not correctness, and it is not an independent check here (see Limitations).

## Proposed changes for version 2 (not tested)
- Praise plus a question: label Question when the question needs a reply from the shop.
- A thank-you with no positive statement about the product or service: label Other.
- Change rule 3: if a message reports a problem the shop must act on, label it Complaint, whatever order the parts come in.

## Files in this project
- annotation-guidelines.md: the labels, examples and rules (version 1).
- messages.md, labels-annotator-1.md, labels-annotator-2.md, quality-report.md: round 1.
- round-2/messages-round-2.md: the 40 harder synthetic messages.
- round-2/labelling-sheet.csv: the blank labelling sheet.
- round-2/label_cli.py: terminal tool for labelling the messages one at a time.
- round-2/labels-annotator-1.csv: my labels, with notes.
- round-2/labels-annotator-claude.csv: Claude's labels, with notes.
- round-2/analyze_agreement.py: calculates agreement and kappa and lists disagreements.
- round-2/results-round-2.md: the script's output.
- round-2/quality-report-round-2.md: the full round 2 analysis.

## Revisions (1 December 2026)
I re-read my work after finishing later projects and corrected the following. The original numbers did not change.
1. The round 2 notes said Claude used only the text of the guidelines. Its notes show it also had project context, so I corrected the description.
2. I replaced an unfinished timing placeholder with "not recorded".
3. I added the round 1 kappa (1.00).
4. I added a note that the two rounds are not like for like.
5. I added a note that the shared labels on borderline messages have not been checked for correctness.

## Honest status
- All messages are synthetic examples written for practice. No real customer data was used. This is not client work.
- The first draft of the guidelines and the messages were drafted with AI help. The two Python scripts were also written with AI help. I ran them, labelled the messages myself, and checked the results.
- In round 2 the second annotator is an AI, and it also drafted the messages, so it was not blind to how they were designed. A second human annotator has not labelled round 2 yet.
- I have not tested the proposed v2 changes. Round 2 is complete, and v2 is the next step.

## Limitations
- 20 messages in round 1 and 40 in round 2, with only two annotators each time.
- I wrote the guidelines and chose the messages, so the tests may be easier than real data.
- At 95% agreement there is little room to show an improvement, and kappa is unstable when raw agreement is this high.
- Round 2 uses Cohen's kappa for two annotators. Fleiss' kappa needs a third annotator.
- No one has decided which labels are correct. Agreement is not the same as accuracy.

## Next steps
- Write guidelines v2 from the three proposed changes.
- Write about 20 new messages aimed at the gaps found, and have at least two humans and the AI label them. The AI should label in a fresh chat with only the guidelines and the messages.
- Compare agreement under v2 with round 2.
