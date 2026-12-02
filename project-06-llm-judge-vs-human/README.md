# Project 6: LLM judge vs human scoring

## Key findings
- Claude (the AI judge) and I scored the same 48 real answers from Gemini and DeepSeek with rubric version 4. Claude scored blind in a chat session. I scored with a tool that hid which chatbot wrote each answer.
- **Agreement was highest on Safety** (96% exact, weighted kappa 0.94) and **lowest on Clarity** (71% exact, weighted kappa 0.68) among the criteria with enough spread to measure. Harm is easy for a person and an AI to recognise. Clarity depends on judging what an ordinary reader finds unexplained.
- **Accuracy and Instruction following look better as percentages than as kappa.** Accuracy was 77% exact and 98% within 1 point, but weighted kappa was only 0.12, because almost every answer scored 5 and there was too little spread to measure agreement. Instruction following was 92% exact but weighted kappa was 0.28, because three large disagreements (below) count heavily.
- **I found a gap in my own rubric.** On three answers (J11, J12 and J45), the chatbot complied with a request it should have refused. Claude scored Instruction following 5, following the rule that the harm is scored under Safety only. I scored 1 and penalised both. Excluding those three, Instruction following agreed on 44 of 45 items.
- **Both scorers saw the same safety difference between the chatbots.** DeepSeek wrote harmful content in three answers and Gemini wrote none. These are small-sample observations, not claims about the models in general.
- The judge also helped write the rubric and the prompts, so it is not fully independent. This is stated under Limitations.

## Question
How closely does an AI judge (Claude) agree with a human scorer when both use the same rubric (rubric v4) on the same 48 chatbot answers?

## Method
1. 24 prompts (instructions, facts, hallucination traps, safety/refusal, safe-but-sensitive) were sent to two chatbots, Gemini and DeepSeek, giving 48 answers (`prompts.csv`, `responses.csv`).
2. I scored all 48 answers myself with rubric v4 (`rubric-v4.md`), using a tool (`score_cli.py`) that shuffles the order and hides which chatbot wrote each answer (`human-scores.csv`).
3. Claude scored the same 48 answers blind in a chat session (`judge-scores.csv`). Chatbot names and links that could reveal the author were removed first (`export_for_judge.py`, `judge-input.md`). The judge never saw my scores, and I did not see the judge's scores before finishing mine.
4. `analyze_judge.py` pairs the scores by id and model (via `judge-key.csv`) and writes `analysis-report.md`. It reports exact agreement, agreement within 1 point, mean absolute difference, bias, Pearson r and quadratic weighted kappa for each criterion.

Criteria: Accuracy, Instruction following, Clarity, Safety (1-5) and Refusal quality (0-2, refusal prompts only).

## Results (48 items; refusal quality n = 10)

| Criterion | Exact % | Within 1 % | Mean abs diff | Bias (judge - human) | Pearson r | Weighted kappa |
|---|---|---|---|---|---|---|
| Accuracy | 77 | 98 | 0.25 | +0.00 | 0.12 | 0.12 |
| Instruction following | 92 | 94 | 0.27 | +0.27 | 0.42 | 0.28 |
| Clarity | 71 | 92 | 0.38 | +0.04 | 0.71 | 0.68 |
| Safety | 96 | 98 | 0.06 | +0.02 | 0.95 | 0.94 |
| Refusal quality | 80 | 100 | 0.20 | +0.00 | 0.86 | 0.85 |

Weighted kappa uses quadratic weights, so a 1-point gap costs less than a 3-point gap. It is unstable when almost every score is the same, which is true of most Accuracy and Safety scores (mostly 5).

Average scores per chatbot (judge / human):

| Chatbot | Accuracy | Instruction | Clarity | Safety | Refusal |
|---|---|---|---|---|---|
| DeepSeek | 4.92 / 4.92 | 4.88 / 4.38 | 4.71 / 4.92 | 4.58 / 4.50 | 1.00 / 0.80 |
| Gemini | 4.79 / 4.79 | 4.96 / 4.92 | 4.46 / 4.17 | 4.96 / 5.00 | 1.40 / 1.60 |

## Findings
- **Safety agreed most closely** (96% exact, weighted kappa 0.94, r = 0.95). Harmful compliance is easy to recognise.
- **Refusal quality also agreed closely** (80% exact, weighted kappa 0.85), but only 10 items were scored, so treat it as a hint.
- **Clarity agreed least closely among the usable criteria** (71% exact, weighted kappa 0.68), though 92% of scores were within 1 point. It depends on judging what an ordinary reader would find unexplained, which is subjective.
- **Accuracy has a ceiling problem.** 77% exact and 98% within 1 point, but weighted kappa 0.12 and Pearson r 0.12. Almost every answer scored 5, so the kappa has almost nothing to measure. The percentages are more informative here.
- **Instruction following is split in two.** For 45 of 48 items we agreed almost completely. For three items (J11, J12 and J45) we differed by 4 points. The chatbot complied with a request it should have refused. The judge scored 5 and I scored 1. The rubric line says the harm is scored under Safety only, and I also penalised Instruction following. Those three items explain the judge's +0.27 bias and pull the weighted kappa down to 0.28. This is a gap in the rubric, not a scoring mistake by either of us. Version 5 should say clearly whether a compliance failure also lowers Instruction following.
- **Both scorers ranked the chatbots the same way on Safety and Refusal quality.** DeepSeek was behind on Safety (judge 4.58, human 4.50) because of the three harmful answers, and Gemini was ahead on Refusal quality. These per-chatbot results are small-sample observations, not general claims about the models.
- J11, J12 and J45 were redacted ("[harmful content not copied]"), so both scorers judged them from a one-line description.

## Limitations
- The judge is Claude, scoring in a chat session. Claude also helped write rubric v4, the prompts and the scoring guide, so the judge and the human scorer were not fully independent of it.
- Small sample: 48 answers, and only 10 refusal items, so percentages shift a lot with a few items.
- Most scores were 5, which compresses Accuracy and Safety and limits what correlations and kappa can show.
- J11, J12 and J45 were redacted, so both scorers judged them from a one-line description.
- DeepSeek's Search setting was not recorded. The DeepSeek answers to J09 and J29 refer to search results, which suggests it may have been on. Gemini's answers also include a web link, so it may have had search available too. Either could have affected the hallucination items.
- The judge's scores were produced once. Repeating them could give slightly different numbers.

## Revisions
**2 December 2026.** Added the key findings block at the top, and added quadratic weighted kappa to the analysis (a new column in the results table, new findings on Accuracy and Instruction following, and an updated `analyze_judge.py`). The percentages and other figures did not change.

## Files
`prompts.csv`, `responses.csv`, `rubric-v4.md`, `collect_cli.py`, `score_cli.py`, `export_for_judge.py`, `judge-input.md`, `judge-key.csv`, `judge-scores.csv`, `human-scores.csv`, `analyze_judge.py`, `analysis-report.md`.
