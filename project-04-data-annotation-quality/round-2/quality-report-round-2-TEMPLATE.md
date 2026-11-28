# Quality Assessment, Round 2: Three Annotators, Guidelines v1

(Template: fill the blanks after running analyze_agreement.py. Delete this line.)

## Setup
- Task: label 40 synthetic customer messages as Complaint, Question, Praise or Other.
- Guidelines: annotation-guidelines.md (version 1, unchanged from round 1).
- Messages: messages-round-2.md. Drafted with AI help and reviewed by me. They include sarcasm, Pidgin, mixed feelings, polite openings followed by problems, plain statements and feature requests.
- Annotators: me, ___ and ___. Each labelled alone, using only the guidelines. Time taken: ___, ___, ___ minutes.

## Results
- All three annotators gave the same label: ___ of 40 messages (___%).
- Fleiss' kappa: ___ (___).
- Pairwise Cohen's kappa: ___, ___, ___.
- Round 1 comparison: round 1 had 20 messages, 2 annotators and 100% raw agreement. Round 2 is harder on purpose.

## Where the guidelines failed
(One short entry per pattern of disagreement. Example format below.)
1. Messages ___ ("___"). Labels: ___. Why it split: ___. Which rule was missing or unclear: ___.
2. ...

## What this number does and does not show
- It shows how consistently three people apply v1 to messages designed to be hard.
- It does not show that the labels are correct.
- It does not show how v1 performs on real customer messages.
- 40 messages and 3 annotators is still a small sample.

## Proposed changes for version 2
- (Write one rule per pattern above.)

## Limitations
- Messages drafted with AI help. All synthetic.
- I scored my own copy and designed the messages, so I may have written them to match patterns I expected.
- Annotators 2 and 3 are friends and not trained annotators.
- Kappa on 4 labels and 40 items has wide uncertainty.
