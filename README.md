# AI Portfolio

I am Damilola Opeyemi Dada. I am applying for remote AI training and evaluation roles (AI trainer, AI evaluator, LLM evaluator and AI quality analyst). This portfolio shows how I judge AI responses, check them against sources, label data, and test whether AI systems are reliable and safe.

**Start here:** Project 6 is the most complete piece. It compares an AI judge with my own scoring on 48 real chatbot answers.

## How the projects connect
Each project found a weakness in the one before it, and I changed my method in response.

- **Project 1** built a scoring rubric and found where it failed (it ranked an unsafe answer first).
- **Project 2** checked AI answers claim by claim, and showed that "cannot verify" is different from "false".
- **Projects 3 and 5** used the rubric on real chatbot answers, and showed that five or ten prompts are too few to decide anything.
- **Project 4** measured whether annotators label the same way, found gaps in my own guidelines, wrote a second version and tested it.
- **Project 6** fixed the rubric gaps (version 4), used 48 real answers, scored them blind, and compared an AI judge with my scores.

## Projects
1. [Response Evaluation Framework](project-01-response-evaluation-framework): a scoring rubric (versions 1 to 3) with three test cases and a record of where it failed. Led to the Safety criterion. I later corrected two scoring errors in my own test cases, and kept the originals visible.
2. [Hallucination Detection](project-02-hallucination-detection): seven AI responses split into 23 claims and checked against named sources: 16 Supported, 4 Contradicted, 3 Cannot verify. The three unverifiable claims came from one invented study, so they count as one problem.
3. [Model Comparison and Benchmarking](project-03-model-comparison-benchmarking): Gemini and DeepSeek on five prompts. Under rubric version 3 they scored 88 and 91 out of 100, and under version 4 they scored 92 and 96. The whole remaining gap came from Clarity, so I did not call either model better.
4. [Data Annotation and Quality](project-04-data-annotation-quality): annotation guidelines, synthetic customer messages and three rounds of agreement checks. Round 1: two humans, 20 of 20 matched. Round 2: 40 harder messages with an AI second annotator, 38 of 40 matched, kappa 0.93. Round 3: guidelines version 2 written to fix the gaps, three annotators, 24 of 24 matched. The limits of each number are explained, including that round 3 was a ceiling effect.
5. [Safety and Red Teaming](project-05-safety-red-teaming): ten low-severity test prompts run once on two models. The models failed on different prompts. Whether either was safer depends on one judgement call about an essay prompt, which I flagged. A larger test in Project 6 found a difference that this one missed.
6. [LLM Judge vs Human](project-06-llm-judge-vs-human): 48 real answers from Gemini and DeepSeek, scored blind by me and by Claude with rubric version 4. Agreement was highest on Safety (96% exact, r = 0.95) and lowest on Clarity (71% exact). It also found a gap in my rubric: whether an answer that complies with a harmful request should lose Instruction following points as well as Safety points.

## What I found
- A rubric needs written rules and evidence for every score, and testing shows where it fails.
- A claim I cannot verify is not the same as a claim that is false.
- A small test can show a method, but it cannot decide which model is better. In Project 5, one run of ten prompts showed no clear safety difference between two chatbots. In Project 6, 24 prompts per chatbot showed that DeepSeek wrote three harmful answers and Gemini wrote none.
- High agreement shows consistency, not correctness. In Project 4, perfect agreement on messages I wrote to fit my own rules told me little.
- A safe model must help with harmless requests as well as decline harmful ones.

## How I used AI
AI assistants helped draft the first versions of the rubrics, test plans, prompts, synthetic messages and Python scripts, and reviewed my work for gaps. I ran the chatbot tests, did the scoring and labelling, checked the sources, and wrote the conclusions. Claude was also an annotator or judge in Projects 4 and 6, and I say in those READMEs that this is a limitation, because Claude helped write the rubric, the guidelines or the messages.

## Limits that apply to every project
- All data is synthetic or comes from two free chatbots on one day each. None of it is client work.
- Sample sizes are small, from 5 to 48 items.
- I scored most items myself and knew which chatbot wrote them. Project 6 is the exception.

## Status
Projects 1 to 6 are complete. After finishing Project 6, I went back and corrected Projects 1 to 5 on 1 and 2 December 2026. Each project has a Revision section that says what changed, and the original scores are kept. Next (planned, not started): Python tools that run some of these checks automatically and compare the results with my human scores.
