"""
Round 2 agreement analysis for Project 4 (standard library only, no installs).

Usage:
    python analyze_agreement.py labels-annotator-1.csv labels-annotator-2.csv labels-annotator-3.csv

Each CSV has the columns: #, message, label, note   (the Google Sheet exported as CSV).
Prints a report and writes results-round-2.md next to the script.
"""
import csv
import sys
from itertools import combinations
from collections import Counter

LABELS = ["Complaint", "Question", "Praise", "Other"]


def read_labels(path):
    rows = []
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        next(reader)  # skip header row
        for r in reader:
            if not r or not r[0].strip():
                continue
            num = int(r[0].strip())
            message = r[1].strip()
            label = r[2].strip().capitalize() if len(r) > 2 else ""
            note = r[3].strip() if len(r) > 3 else ""
            rows.append((num, message, label, note))
    return rows


def cohen_kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[l] / n) * (cb[l] / n) for l in LABELS)
    if pe == 1:
        return po, None
    return po, (po - pe) / (1 - pe)


def fleiss_kappa(columns):
    """columns: list of label lists, one list per annotator, same length."""
    n_raters = len(columns)
    n_items = len(columns[0])
    counts = []  # per item: Counter of labels
    for i in range(n_items):
        counts.append(Counter(col[i] for col in columns))
    p_items = []
    for c in counts:
        s = sum(v * v for v in c.values())
        p_items.append((s - n_raters) / (n_raters * (n_raters - 1)))
    p_bar = sum(p_items) / n_items
    p_cat = {l: sum(c[l] for c in counts) / (n_items * n_raters) for l in LABELS}
    p_e = sum(v * v for v in p_cat.values())
    if p_e == 1:
        return None
    return (p_bar - p_e) / (1 - p_e)


def describe(k):
    if k is None:
        return "undefined"
    if k < 0:
        return "worse than chance"
    if k <= 0.20:
        return "slight"
    if k <= 0.40:
        return "fair"
    if k <= 0.60:
        return "moderate"
    if k <= 0.80:
        return "substantial"
    return "almost perfect"


def fmt(k):
    return "undefined" if k is None else f"{k:.2f} ({describe(k)})"


def main(paths):
    if len(paths) < 2:
        sys.exit("Please give at least two CSV files (three recommended).")
    data = [read_labels(p) for p in paths]
    n = len(data[0])
    for p, d in zip(paths, data):
        if len(d) != n:
            sys.exit(f"{p} has {len(d)} rows but {paths[0]} has {n}. All files need the same rows.")
        bad = [(num, lab) for num, _, lab, _ in d if lab not in LABELS]
        if bad:
            sys.exit(f"{p} has invalid or empty labels at rows: {bad[:10]}")
    for d in data[1:]:
        if [x[0] for x in d] != [x[0] for x in data[0]]:
            sys.exit("Row numbers do not line up between the files.")

    names = [f"Annotator {i + 1}" for i in range(len(data))]
    cols = [[x[2] for x in d] for d in data]
    out = []
    out.append(f"# Round 2 agreement results\n\nMessages: {n}. Annotators: {len(data)}.\n")

    out.append("## Label counts per annotator\n")
    out.append("| Annotator | " + " | ".join(LABELS) + " |")
    out.append("|---|" + "---|" * len(LABELS))
    for nm, col in zip(names, cols):
        c = Counter(col)
        out.append(f"| {nm} | " + " | ".join(str(c[l]) for l in LABELS) + " |")

    out.append("\n## Agreement\n")
    all_same = sum(len({col[i] for col in cols}) == 1 for i in range(n))
    out.append(f"- All annotators gave the same label: {all_same} of {n} messages ({all_same / n:.0%}).")
    if len(data) >= 3:
        out.append(f"- Fleiss' kappa (all annotators): {fmt(fleiss_kappa(cols))}")
    out.append("\n| Pair | Raw agreement | Cohen's kappa |")
    out.append("|---|---|---|")
    for (i, a), (j, b) in combinations(list(enumerate(cols)), 2):
        po, k = cohen_kappa(a, b)
        out.append(f"| {names[i]} and {names[j]} | {po:.0%} | {fmt(k)} |")
    out.append("\nKappa bands (Landis and Koch): 0.00-0.20 slight, 0.21-0.40 fair, 0.41-0.60 moderate, 0.61-0.80 substantial, 0.81-1.00 almost perfect.")

    out.append("\n## Messages where the annotators did not all agree\n")
    out.append("| # | Message | " + " | ".join(names) + " |")
    out.append("|---|---|" + "---|" * len(names))
    split = []
    for i in range(n):
        labs = [col[i] for col in cols]
        if len(set(labs)) > 1:
            split.append(i)
            msg = data[0][i][1].replace("|", "/")
            out.append(f"| {data[0][i][0]} | {msg} | " + " | ".join(labs) + " |")
    if not split:
        out.append("| - | No disagreements | | | |")

    out.append("\n## Notes written on the disagreements\n")
    any_note = False
    for i in split:
        for nm, d in zip(names, data):
            if d[i][3]:
                any_note = True
                out.append(f"- Message {d[i][0]}, {nm}: {d[i][3]}")
    if not any_note:
        out.append("- No notes were written on the disagreements.")

    text = "\n".join(out) + "\n"
    print(text)
    with open("results-round-2.md", "w", encoding="utf-8") as f:
        f.write(text)
    print("Saved to results-round-2.md")


if __name__ == "__main__":
    main(sys.argv[1:])
