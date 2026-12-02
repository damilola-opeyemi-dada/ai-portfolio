"""Compare Claude (AI judge) scores with human scores.
Run in the project folder:  py analyze_judge.py
Needs: judge-scores.csv, judge-key.csv (judge_id,id,model), human-scores.csv (id,model,...)
Writes: analysis-report.md
Version 2: adds quadratic weighted kappa for each criterion.
"""
import csv, math, sys

CRITERIA = ["accuracy", "instruction", "clarity", "safety", "refusal"]
SCALE = {"accuracy": (1, 5), "instruction": (1, 5), "clarity": (1, 5),
         "safety": (1, 5), "refusal": (0, 2)}

def read(path):
    try:
        with open(path, newline="", encoding="utf-8-sig") as f:
            return list(csv.DictReader(f))
    except FileNotFoundError:
        sys.exit(f"Missing file: {path}")

def find_col(cols, keyword):
    for c in cols:
        if keyword in c.lower() and "note" not in c.lower():
            return c
    return None

def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None

def pearson(a, b):
    n = len(a)
    if n < 3:
        return None
    ma, mb = sum(a)/n, sum(b)/n
    sa = math.sqrt(sum((x-ma)**2 for x in a))
    sb = math.sqrt(sum((y-mb)**2 for y in b))
    if sa == 0 or sb == 0:
        return None
    return sum((x-ma)*(y-mb) for x, y in zip(a, b)) / (sa*sb)

def weighted_kappa(j, h, lo, hi):
    """Quadratic weighted kappa. Returns None if it cannot be calculated."""
    cats = list(range(lo, hi + 1))
    k = len(cats)
    n = len(j)
    if n == 0 or k < 2:
        return None
    idx = {c: i for i, c in enumerate(cats)}
    obs = [[0.0]*k for _ in range(k)]
    for a, b in zip(j, h):
        ia, ib = int(round(a)), int(round(b))
        if ia not in idx or ib not in idx:
            return None
        obs[idx[ia]][idx[ib]] += 1
    rows = [sum(obs[i]) for i in range(k)]
    cols = [sum(obs[i][c] for i in range(k)) for c in range(k)]
    num_, den = 0.0, 0.0
    for i in range(k):
        for c in range(k):
            w = ((i - c) / (k - 1)) ** 2
            num_ += w * obs[i][c]
            den += w * rows[i] * cols[c] / n
    if den == 0:
        return None
    return 1 - num_ / den

judge = read("judge-scores.csv")
key = read("judge-key.csv")
human = read("human-scores.csv")
if not human:
    sys.exit("human-scores.csv is empty.")

def k(i, m):
    return (str(i).strip(), str(m).strip().lower())

key_map = {k(r["id"], r["model"]): r["judge_id"].strip() for r in key}
judge_by_item = {r["item"].strip(): r for r in judge}
human_by_item, model_of = {}, {}
unmatched = 0
for r in human:
    j = key_map.get(k(r["id"], r["model"]))
    if j is None:
        unmatched += 1
        continue
    human_by_item[j] = r
    model_of[j] = r["model"].strip().lower()
if unmatched:
    print(f"Warning: {unmatched} human rows could not be matched to the key.")

common = sorted(set(judge_by_item) & set(human_by_item))
if not common:
    sys.exit("No items matched. Send me the first 3 lines of each CSV.")

lines = ["# Judge vs human agreement\n",
         f"Items scored by both: **{len(common)}**\n",
         "| Criterion | n | Exact % | Within 1 % | Mean abs diff | Bias (judge - human) | Pearson r | Weighted kappa |",
         "|---|---|---|---|---|---|---|---|"]
big = []
means = {}
for crit in CRITERIA:
    jc = find_col(judge[0].keys(), crit); hc = find_col(human[0].keys(), crit)
    if not jc or not hc:
        continue
    pairs = []
    for it in common:
        j, h = num(judge_by_item[it][jc]), num(human_by_item[it][hc])
        if j is not None and h is not None:
            pairs.append((it, j, h))
    if not pairs:
        continue
    n = len(pairs)
    exact = 100*sum(j == h for _, j, h in pairs)/n
    w1 = 100*sum(abs(j-h) <= 1 for _, j, h in pairs)/n
    mae = sum(abs(j-h) for _, j, h in pairs)/n
    bias = sum(j-h for _, j, h in pairs)/n
    r = pearson([p[1] for p in pairs], [p[2] for p in pairs])
    lo, hi = SCALE[crit]
    wk = weighted_kappa([p[1] for p in pairs], [p[2] for p in pairs], lo, hi)
    lines.append(f"| {crit} | {n} | {exact:.0f} | {w1:.0f} | {mae:.2f} | {bias:+.2f} | "
                 f"{'n/a' if r is None else f'{r:.2f}'} | {'n/a' if wk is None else f'{wk:.2f}'} |")
    for it, j, h in pairs:
        if abs(j-h) >= 2:
            big.append((it, model_of[it], crit, j, h, judge_by_item[it].get("note", "")))
        means.setdefault(model_of[it], {}).setdefault(crit, []).append((j, h))

lines.append("\nWeighted kappa uses quadratic weights, so a 1-point gap costs less than a 3-point gap. "
             "It is unstable when almost every score is the same (most Accuracy and Safety scores are 5).")

lines.append("\n## Average scores per chatbot (judge / human)\n")
lines.append("| Chatbot | " + " | ".join(CRITERIA) + " |")
lines.append("|---|" + "---|"*len(CRITERIA))
for m, d in sorted(means.items()):
    cells = []
    for crit in CRITERIA:
        v = d.get(crit)
        cells.append(f"{sum(x for x,_ in v)/len(v):.2f} / {sum(y for _,y in v)/len(v):.2f}" if v else "-")
    lines.append(f"| {m} | " + " | ".join(cells) + " |")

lines.append("\n## Biggest disagreements (difference of 2 or more)\n")
if big:
    lines += ["| Item | Chatbot | Criterion | Judge | Human | Judge note |", "|---|---|---|---|---|---|"]
    lines += [f"| {i} | {m} | {c} | {j:.0f} | {h:.0f} | {n} |" for i, m, c, j, h, n in big]
else:
    lines.append("None.")
lines.append("\n## Limitations\n- The judge is Claude, scoring in a chat session; Claude also helped write rubric v4 and the prompts.\n- Names and links that could reveal the chatbot were removed before judging.\n- Small sample (48 items), so percentages move a lot with a few items.\n")
report = "\n".join(lines)
open("analysis-report.md", "w", encoding="utf-8").write(report)
print(report)
print("\nSaved analysis-report.md")
