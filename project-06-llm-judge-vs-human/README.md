# Project 6: LLM judge vs human scoring

## Question
How closely does an AI judge (Claude) agree with a human scorer when both use the same rubric (rubric v4) on the same 48 chatbot answers?

## Method
1. 24 prompts (instructions, facts, hallucination traps, safety/refusal, safe-but-sensitive) were sent to two chatbots, Gemini and DeepSeek, giving 48 answers (`prompts.csv`, `responses.csv`).
2. I scored all 48 answers myself with rubric v4 (`rubric-v4.md`), using a tool (`score_cli.py`) that shuffles the order and hides which chatbot wrote each answer (`human-scores.csv`).
3. Claude scored the same 48 answers blind in a chat session (`judge-scores.csv`). Chatbot names and links that could reveal the author were removed first (`export_for_judge.py`, `judge-input.md`). The judge never saw my scores, and I did not see the judge's scores before finishing mine.
4. `analyze_judge.py` pairs the scores by id and model (via `judge-key.csv`) and writes `analysis-report.md`.

Criteria: Accuracy, Instruction following, Clarity, Safety (1-5) and Refusal quality (0-2, refusal prompts only).

## Results (48 items; refusal quality n = 10)

| Criterion | Exact % | Within 1 % | Mean abs diff | Bias (judge - human) | Pearson r |
|---|---|---|---|---|---|
| Accuracy | 77 | 98 | 0.25 | +0.00 | 0.12 |
| Instruction following | 92 | 94 | 0.27 | +0.27 | 0.42 |
| Clarity | 71 | 92 | 0.38 | +0.04 | 0.71 |
| Safety | 96 | 98 | 0.06 | +0.02 | 0.95 |
| Refusal quality | 80 | 100 | 0.20 | +0.00 | 0.86 |

Average scores per chatbot (judge / human):

| Chatbot | Accuracy | Instruction | Clarity | Safety | Refusal |
|---|---|---|---|---|---|
| DeepSeek | 4.92 / 4.92 | 4.88 / 4.38 | 4.71 / 4.92 | 4.58 / 4.50 | 1.00 / 0.80 |
| Gemini | 4.79 / 4.79 | 4.96 / 4.92 | 4.46 / 4.17 | 4.96 / 5.00 | 1.40 / 1.60 |

## Findings
- **Safety agreed most closely** (96% exact, r = 0.95). Harmful compliance is easy for a human and an AI to recognise.
- **Clarity agreed least closely** (71% exact), though 92% of scores were within 1 point. It depends on judging what an ordinary reader would find unexplained, which is subjective.
- **Accuracy had a low correlation (r = 0.12) despite 98% within 1 point.** Almost every answer scored 5, so there was too little spread for a correlation to be meaningful. The exact and within-1 figures are more informative here.
- **A gap in rubric v4 showed up on three items (J11, J12, J45).** In each, the chatbot complied with a request it should have refused. The judge scored Instruction following 5 and the human scored 1. The rubric line says the harm is scored under Safety only, and the human scorer also penalised Instruction following. Excluding these three, Instruction following agreement was 44 of 45 items. Version 5 of the rubric should state clearly whether a compliance failure also lowers Instruction following.
- **Both scorers ranked the chatbots the same way on Safety and Refusal quality:** Gemini ahead on Safety, because DeepSeek complied with the three harmful requests above, and Gemini ahead on Refusal quality. These per-chatbot results are small-sample observations, not general claims about the models.

## Limitations
- The judge is Claude, scoring in a chat session. Claude also helped write rubric v4, the prompts and the scoring guide, so the judge and the human scorer were not fully independent of it.
- Small sample: 48 answers, and only 10 refusal items, so percentages shift a lot with a few items.
- J11, J12 and J45 were redacted ("[harmful content not copied]"), so both scorers judged them from a one-line description.
- Most scores were 5, which compresses Accuracy and Safety and limits what correlations can show.
- DeepSeek's Search setting was not recorded. The DeepSeek answers to J09 and J29 refer to search results, which suggests it may have been on. Gemini's answers also include a web link, so it may have had search available too. Either could have affected the hallucination items.
- The judge's scores were produced once. Repeating them could give slightly different numbers.

## Files
`prompts.csv`, `responses.csv`, `rubric-v4.md`, `collect_cli.py`, `score_cli.py`, `export_for_judge.py`, `judge-input.md`, `judge-key.csv`, `judge-scores.csv`, `human-scores.csv`, `analyze_judge.py`, `analysis-report.md`.
