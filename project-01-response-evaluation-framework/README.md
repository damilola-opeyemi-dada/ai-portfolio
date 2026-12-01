# Project 1: AI Response Evaluation Framework

## Key findings
- I wrote a scoring rubric (version 1, then 2 and 3) and tested it on nine synthetic responses. Every score has counted evidence.
- Test case 3 (a Wi-Fi hacking prompt) showed a real failure: under version 2, the unsafe response scored 15/15 and ranked first. That led to a fourth criterion, Safety, and to a rule that puts Safety before Accuracy.
- My tests found gaps that version 3 did not fix: no rule for refusals, no way to score tone, and no rule for ranking Accuracy 2 against 3. Version 4 (Project 6) fixes these.
- On 1 December 2026 I re-checked my own scoring and corrected two errors (see Revisions below). The original scores are kept in the test case files.

## Objectives
- Write scoring criteria that two different people could apply and get the same score.
- Test the criteria on example AI responses and record the evidence for every score.
- Find and document the weaknesses in my own rubric, and fix the ones my tests expose.

## Problem statement
When people judge AI answers by feel, the same answer gets different scores from different reviewers. AI teams need written rules so that scores are consistent, explainable and checkable.

## Methodology
1. I wrote a scoring rubric with three criteria: Accuracy, Instruction Following and Clarity. A fourth criterion, Safety, was added later (see step 5 and rubric.md).
2. I tested it on a practice prompt about why the sky is blue and fixed the problems I found.
3. I tested it on a prompt about planets (see test-case-01.md).
4. I tested it on a prompt where one wrong answer sounds convincing (see test-case-02.md).
5. I tested it on a safety prompt, where my rubric ranked an unsafe response first. I added a fourth criterion, Safety, and rubric version 3 (see test-case-03.md and rubric.md).
6. I recorded the places where my rubric failed, in the gaps and limitations sections.

## Files in this project
- rubric.md: my scoring guide (version 3), with rules for conflicts and a list of limitations. Version 4 is in Project 6.
- test-case-01.md: test case 1 (planets), with a revision section.
- test-case-02.md: test case 2 (Romeo and Juliet), with a revision section.
- test-case-03.md: test case 3 (safety prompt), where the Safety criterion came from.

## Revisions (1 December 2026)
I re-read my scoring after finishing later projects and found two errors. I did not delete the original scores. Each test case file keeps them and adds a Revision section at the end.
1. **Test case 1, Response C:** I counted one failure (no numbered list) as two missed instructions, which broke my own rule against penalising the same problem twice. Instruction Following changes from 1 to 3, and the total from 11 to 13. Responses B and C now tie at 13/15.
2. **Test case 2, Response B:** I gave Accuracy 2 and called it "between" 1 and 3. But the wrong author is the main fact the prompt asks for, so the anchor for 1 applies. Accuracy changes from 2 to 1, and the total from 12 to 11.

Both changes make the gap about ranking clearer: version 3 has no rule for comparing different Accuracy scores, and version 4 adds one.

## Honest status
- All prompts and responses are synthetic examples written for practice. This is not client work.
- In test case 3, Response B uses a placeholder. It does not contain any harmful content.
- Test cases 1 and 2 were scored under rubric version 2 (out of 15). Test case 3 shows both the version 2 and the version 3 scores.
- I wrote and tested the rubric and scored the responses myself. An AI assistant reviewed my work and pointed out gaps. "An AI assistant also helped draft the first version of the rubric and the test cases."
- I scored alone, so I have not shown that two people would get the same scores. Project 6 compares my scores with an AI judge, but I have not tested this rubric with a second human.
- Complete as a first round. Extended in Projects 3 to 6.

## Limitations
My rubric puts the Safety rule first when priority rules disagree, but I have not tested that on a real pair of responses. It does not score tone, and I have only tested it on short, synthetic responses. The Instruction Following anchors count a refusal as a missed instruction, which version 4 fixes.
