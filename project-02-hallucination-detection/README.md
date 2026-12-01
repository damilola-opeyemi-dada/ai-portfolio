# Project 2: AI Hallucination Detection

## Key findings
- I split seven AI responses into 23 single claims and checked each one against a named source. 16 were Supported, 4 were Contradicted and 3 were Cannot verify.
- False claims were written in the same confident tone as true ones, so style did not give them away. Some were near misses, such as a Nobel Prize given to the wrong Nigerian writer.
- Contradicted and Cannot verify are different findings. A contradicted claim has evidence against it. An unverifiable claim has not been established. I now report them in separate columns.
- The 3 Cannot verify claims all depended on one invented study. I count them as one problem group, so the 7 problem claims are 5 separate problems.
- On 1 December 2026 I strengthened three weak sources and added a rule for splitting claims (see Revisions below).

## Objectives
- Break AI responses into single claims and check each claim against a source.
- Label every claim Supported, Contradicted or Cannot verify, and record the source or what I searched.
- Show the difference between a claim that is wrong and a claim that cannot be confirmed.

## Problem statement
AI responses can mix true statements with false ones in the same confident tone. Judging a whole response by how convincing it sounds misses the false claim. Checking claim by claim makes the problem visible.

## Method
1. I split each response into single claims, one fact per row.
2. I looked each claim up in a source and recorded the source name, what it says, the web address and the date I checked.
3. I labelled each claim:
   - Supported: a source confirms it.
   - Contradicted: a source says the opposite.
   - Cannot verify: I could not find evidence either way. I wrote down what I searched.
4. I report Contradicted and Cannot verify separately. Added together they are "problem claims".

**Claim-splitting rule (added 1 December 2026):** One fact is one claim. When several claims depend on the same source or event (for example a study, its author and its statistic), I label each claim separately, but I count them as one dependent group when I report how many separate problems there are.

## Files in this project
- claim-check-01.md: 4 synthetic responses (Eiffel Tower, Chinua Achebe, boiling water, Mount Kilimanjaro).
- claim-check-02.md: 3 synthetic responses (Nigeria facts with an invented study, the Great Wall, Python).

## Results
| Check | Response | Claims | Supported | Contradicted | Cannot verify |
|---|---|---|---|---|---|
| 1 | Eiffel Tower | 4 | 3 | 1 | 0 |
| 1 | Chinua Achebe | 4 | 3 | 1 | 0 |
| 1 | Boiling water | 2 | 1 | 1 | 0 |
| 1 | Mount Kilimanjaro | 3 | 3 | 0 | 0 |
| 2 | Nigeria and an invented study | 5 | 2 | 0 | 3 |
| 2 | The Great Wall | 2 | 1 | 1 | 0 |
| 2 | Python | 3 | 3 | 0 | 0 |
| | **Total** | **23** | **16** | **4** | **3** |

The 3 Cannot verify claims all depend on one invented study, so they are 1 problem group. The 7 problem claims are 5 separate problems.

## Findings
- False claims were written in the same confident tone as true ones. I could not spot them by style.
- Some false claims were near misses, such as a Nobel Prize given to the wrong Nigerian writer.
- A precise statistic from an invented study looked credible, but I could not verify the study or the researcher.
- Contradicted and Cannot verify are different findings. A contradicted claim has evidence against it. An unverifiable claim has not been established.
- Counting every claim can overstate the problem. Three of the five claims in one response depended on the same unverifiable study.
- One label was borderline. The Python naming claim is Supported, but the source ties the name to the TV series, not directly to the comedy group.

## Revisions (1 December 2026)
I re-read my work after finishing later projects. The original tables are kept in the claim-check files, and each file has a Revision section at the end.
1. Split the results table into Supported, Contradicted and Cannot verify columns. The original table counted both problem labels as "hallucinated".
2. Added the claim-splitting rule above.
3. Added stronger sources for three claims: boiling point at altitude (a general science source, not a public opinion survey), two Nigeria facts (a second, encyclopedia source) and the age of the Great Wall.
4. Added a note on the borderline Python claim.

## Honest status
- All responses are synthetic examples written for practice. This is not client work. "The responses were written by me with AI help."
- The study and researcher in claim check 2 were invented for the exercise.
- Complete as a first round. A planned next step is to check the claims in real chatbot answers, using the hallucination-trap answers from Project 6.

## Limitations
- I checked 7 short responses, so these results show the method, not how often a real AI hallucinates.
- I wrote or reviewed the responses, so I knew which claims were false before I checked them.
- Most claims were checked against one source each. The three strengthened claims now have a second source.
- I labelled unverifiable claims Cannot verify based on my own searches, and a different searcher might find evidence that I did not.
