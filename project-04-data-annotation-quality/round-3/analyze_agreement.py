"""
Round 3 agreement analysis (standard library only, no installs).

Usage:
    python analyze_agreement.py labels-me.csv labels-friend.csv labels-claude.csv
    python analyze_agreement.py labels-me.csv labels-friend.csv labels-claude.csv --key intended-labels.csv
    python analyze_agreement.py labels-me.csv labels-friend.csv labels-claude.csv --key intended-labels.csv --v1 labels-claude-v1.csv

Each labels CSV has the columns: #, message, label, note.
--key  : the intended labels (columns #, intended, rule, type). Open it only after all labelling is finished.
--v1   : optional. Claude's labels under guidelines v1, to see which labels changed under v2.
Prints a report and writes results-round-3.md next to the script.
"""
import csv
import os
import sys
from collections import Counter
from itertools import combinations

LABELS = ["Complaint", "Question", "Praise", "Other"]


def read_labels(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader)
        for r in reader:
            if not r or not r[0].strip():
                continue
            rows.append((int(r[0].strip()), r[1].strip(),
                         r[2].strip().capitalize() if len(r) > 2 else "",
                         r[3].strip() if len(r) > 3 else ""))
    return rows


def read_key(path):
    key = {}
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader)
        for r in reader:
            if r and r[0].strip():
                key[int(r[0].strip())] = (r[1].strip(), r[2].strip(), r[3].strip())
    return key


def cohen_kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[l] / n) * (cb[l] / n) for l in LABELS)
    return po, (None if pe == 1 else (po - pe) / (1 - pe))


def fleiss_kappa(cols):
    r, n = len(cols), len(cols[0])
    counts = [Counter(c[i] for c in cols) for i in range(n)]
    p_i = [(sum(v * v for v in c.values()) - r) / (r * (r - 1)) for c in counts]
    p_bar = sum(p_i) / n
    p_e = sum((sum(c[l] for c in counts) / (n * r)) ** 2 for l in LABELS)
    return None if p_e == 1 else (p_bar - p_e) / (1 - p_e)


def describe(k):
    if k is None: return "undefined"
    if k < 0: return "worse than chance"
    for top, name in [(0.20, "slight"), (0.40, "fair"), (0.60, "moderate"), (0.80, "substantial")]:
        if k <= top: return name
    return "almost perfect"


def fmt(k):
    return "undefined" if k is None else f"{k:.2f} ({describe(k)})"


def name_of(p):
    n = os.path.basename(p).replace(".csv", "")
    return n[len("labels-"):] if n.startswith("labels-") else n


def main(argv):
    files, key_path, v1_path = [], None, None
    i = 0
    while i < len(argv):
        if argv[i] == "--key": key_path = argv[i + 1]; i += 2
        elif argv[i] == "--v1": v1_path = argv[i + 1]; i += 2
        else: files.append(argv[i]); i += 1
    if len(files) < 2:
        sys.exit("Please give at least two labels CSV files (three recommended).")

    data = [read_labels(p) for p in files]
    names = [name_of(p) for p in files]
    n = len(data[0])
    for p, d in zip(files, data):
        if len(d) != n:
            sys.exit(f"{p} has {len(d)} rows but {files[0]} has {n}.")
        bad = [(num, lab) for num, _, lab, _ in d if lab not in LABELS]
        if bad:
            sys.exit(f"{p} has invalid or empty labels at rows: {bad[:10]}")
    cols = [[x[2] for x in d] for d in data]
    nums = [x[0] for x in data[0]]

    key = read_key(key_path) if key_path else None

    out = [f"# Round 3 agreement results (guidelines v2)\n\nMessages: {n}. Annotators: {', '.join(names)}.\n"]
    out.append("## Label counts per annotator\n")
    out.append("| Annotator | " + " | ".join(LABELS) + " |")
    out.append("|---|" + "---|" * len(LABELS))
    for nm, col in zip(names, cols):
        c = Counter(col)
        out.append(f"| {nm} | " + " | ".join(str(c[l]) for l in LABELS) + " |")

    out.append("\n## Agreement between annotators\n")
    same = [i for i in range(n) if len({c[i] for c in cols}) == 1]
    out.append(f"- All annotators gave the same label: {len(same)} of {n} messages ({len(same) / n:.0%}).")
    if len(cols) >= 3:
        out.append(f"- Fleiss' kappa (all annotators): {fmt(fleiss_kappa(cols))}")
    out.append("\n| Pair | Raw agreement | Cohen's kappa |")
    out.append("|---|---|---|")
    for (i, a), (j, b) in combinations(list(enumerate(cols)), 2):
        po, k = cohen_kappa(a, b)
        out.append(f"| {names[i]} and {names[j]} | {po:.0%} | {fmt(k)} |")
    out.append("\nKappa bands (Landis and Koch): 0.00-0.20 slight, 0.21-0.40 fair, 0.41-0.60 moderate, 0.61-0.80 substantial, 0.81-1.00 almost perfect.")

    if key:
        types = {num: key[num][2] for num in nums}
        out.append("\n## Agreement by message type\n")
        out.append("| Message type | Messages | All annotators agree |")
        out.append("|---|---|---|")
        for t in ["v2-target", "control"]:
            idx = [i for i in range(n) if types[nums[i]] == t]
            ag = sum(1 for i in idx if i in same)
            out.append(f"| {t} | {len(idx)} | {ag} of {len(idx)} |")
        out.append("\n## Match with the intended label\n")
        out.append("The intended label is my own reading of the v2 rules, written before labelling. It is a check on whether the rules work as written, not proof of a correct label.\n")
        out.append("| Annotator | All messages | v2-target | control |")
        out.append("|---|---|---|---|")
        for nm, col in zip(names, cols):
            tot = sum(col[i] == key[nums[i]][0] for i in range(n))
            tt = [i for i in range(n) if types[nums[i]] == "v2-target"]
            cc = [i for i in range(n) if types[nums[i]] == "control"]
            out.append(f"| {nm} | {tot} of {n} | {sum(col[i] == key[nums[i]][0] for i in tt)} of {len(tt)} | {sum(col[i] == key[nums[i]][0] for i in cc)} of {len(cc)} |")

    out.append("\n## Messages where the annotators did not all agree\n")
    out.append("| # | Message | " + " | ".join(names) + (" | Intended |" if key else " |"))
    out.append("|---|---|" + "---|" * len(names) + ("---|" if key else ""))
    split = [i for i in range(n) if i not in same]
    for i in split:
        row = f"| {nums[i]} | {data[0][i][1].replace('|', '/')} | " + " | ".join(c[i] for c in cols)
        row += (f" | {key[nums[i]][0]} |" if key else " |")
        out.append(row)
    if not split:
        out.append("| - | No disagreements |" + " |" * (len(names) + (1 if key else 0)))

    if key:
        out.append("\n## Messages where any annotator differs from the intended label\n")
        out.append("| # | Message | Type | Rule | Intended | " + " | ".join(names) + " |")
        out.append("|---|---|---|---|---|" + "---|" * len(names))
        found = False
        for i in range(n):
            if any(c[i] != key[nums[i]][0] for c in cols):
                found = True
                k = key[nums[i]]
                out.append(f"| {nums[i]} | {data[0][i][1].replace('|', '/')} | {k[2]} | {k[1]} | {k[0]} | " + " | ".join(c[i] for c in cols) + " |")
        if not found:
            out.append("| - | None | | | | " + " | ".join("" for _ in names) + " |")

    out.append("\n## Notes written on the disagreements\n")
    anyn = False
    for i in split:
        for nm, d in zip(names, data):
            if d[i][3]:
                anyn = True
                out.append(f"- Message {nums[i]}, {nm}: {d[i][3]}")
    if not anyn:
        out.append("- No notes were written on the disagreements.")

    if v1_path:
        cl = [j for j, nm in enumerate(names) if "claude" in nm.lower()]
        if not cl:
            out.append("\n## Claude: labels under v1 and v2\n\nNo annotator file with 'claude' in its name, so the v1 comparison was skipped.")
        else:
            v1 = read_labels(v1_path)
            if len(v1) != n:
                sys.exit(f"{v1_path} has {len(v1)} rows but expected {n}.")
            v1l = [x[2] for x in v1]
            v2l = cols[cl[0]]
            ch = [i for i in range(n) if v1l[i] != v2l[i]]
            out.append("\n## Claude: labels under v1 and v2\n")
            out.append(f"Claude changed its label on {len(ch)} of {n} messages when the guidelines changed from v1 to v2.\n")
            if ch:
                out.append("| # | Message | v1 label | v2 label | Type |" if key else "| # | Message | v1 label | v2 label |")
                out.append("|---|---|---|---|---|" if key else "|---|---|---|---|")
                for i in ch:
                    row = f"| {nums[i]} | {data[0][i][1].replace('|', '/')} | {v1l[i]} | {v2l[i]} |"
                    if key: row += f" {key[nums[i]][2]} |"
                    out.append(row)
            if key:
                changed_ctrl = [i for i in ch if key[nums[i]][2] == "control"]
                out.append(f"\nChanges on control messages (where v2 should change nothing): {len(changed_ctrl)}.")

    text = "\n".join(out) + "\n"
    print(text)
    with open("results-round-3.md", "w", encoding="utf-8") as f:
        f.write(text)
    print("Saved to results-round-3.md")


if __name__ == "__main__":
    main(sys.argv[1:])
