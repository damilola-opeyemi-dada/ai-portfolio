"""
Label the 24 round-3 messages in the VS Code terminal. Standard library only.

Usage:
    python label_cli.py                 (saves to labels-me.csv)

Needs labelling-sheet.csv in the same folder. Progress is saved after every
message, so you can stop with x and run it again later to carry on.
"""
import csv
import os
import sys

SRC = "labelling-sheet.csv"
OUT = sys.argv[1] if len(sys.argv) > 1 else "labels-me.csv"
KEYS = {"c": "Complaint", "q": "Question", "p": "Praise", "o": "Other"}

REMINDER = """
Use ONLY annotation-guidelines-v2.md. Quick reminder of its rules:
 1 One label only (what the customer mainly wants or feels).
 2 Problem + question about it -> Complaint.
 3 Reports something that went wrong -> Complaint (even if fixed, praise last, or minor).
 4 Sarcasm -> label what the customer really means.
 5 Requests for action with no complaint or praise -> Other.
 6 Not sure -> Other, and write a short note why.
 7 Praise + a question that needs a reply -> Question. No reply needed -> Praise.
 8 Thank-you with nothing positive in it -> Other. A positive word makes it Praise.

Keys: c=Complaint  q=Question  p=Praise  o=Other  u=undo last  x=save and quit
"""


def load_rows():
    with open(SRC, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))[1:]
    data = [[r[0], r[1], "", ""] for r in rows]
    if os.path.exists(OUT):
        with open(OUT, newline="", encoding="utf-8-sig") as f:
            old = {r[0]: r for r in list(csv.reader(f))[1:] if r}
        for d in data:
            if d[0] in old:
                d[2] = old[d[0]][2] if len(old[d[0]]) > 2 else ""
                d[3] = old[d[0]][3] if len(old[d[0]]) > 3 else ""
    return data


def save(data):
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["#", "message", "label", "note"])
        w.writerows(data)


def main():
    data = load_rows()
    print(REMINDER)
    i = 0
    while i < len(data):
        if data[i][2]:
            i += 1
            continue
        done = sum(1 for d in data if d[2])
        print(f"\n[{done + 1}/{len(data)}]  #{data[i][0]}")
        print(f"   {data[i][1]}")
        key = input("label (c/q/p/o, u=undo, x=quit): ").strip().lower()
        if key == "x":
            break
        if key == "u":
            prev = [j for j in range(i) if data[j][2]]
            if prev:
                data[prev[-1]][2] = ""
                data[prev[-1]][3] = ""
                i = prev[-1]
                save(data)
            else:
                print("Nothing to undo.")
            continue
        if key not in KEYS:
            print("Please type c, q, p, o, u or x.")
            continue
        data[i][2] = KEYS[key]
        data[i][3] = input("note (optional, Enter to skip): ").strip()
        save(data)
        i += 1
    save(data)
    left = sum(1 for d in data if not d[2])
    if left:
        print(f"\nSaved. {left} messages left. Run the same command again to continue.")
    else:
        print(f"\nAll {len(data)} messages labelled. Saved to {OUT}.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nStopped. Everything you labelled so far is saved. Run the same command to continue.")
