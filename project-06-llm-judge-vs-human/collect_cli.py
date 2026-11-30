"""
Collect chatbot responses in the VS Code terminal. Standard library only.

Usage:
    python collect_cli.py gemini
    python collect_cli.py deepseek

For each prompt in prompts.csv: open a NEW chat in that chatbot, paste the prompt
exactly, copy the FIRST answer, paste it here, then type END on its own line.
Progress is saved after every response. Type QUIT as the first line to stop;
run the same command again to continue.

To see what is saved:        python collect_cli.py gemini list
To redo one prompt (e.g. 5): python collect_cli.py gemini 5
"""
import csv
import os
import sys

if len(sys.argv) < 2:
    sys.exit("Please give the model name, for example: python collect_cli.py gemini")
MODEL = sys.argv[1].strip().lower()
PROMPTS = "prompts.csv"
OUT = "responses.csv"
HEADER = ["id", "category", "prompt", "model", "response"]


def load_prompts():
    with open(PROMPTS, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def load_responses():
    if not os.path.exists(OUT):
        return []
    with open(OUT, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def save(rows):
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=HEADER)
        w.writeheader()
        w.writerows(rows)


def read_response():
    lines = []
    while True:
        line = input()
        if not lines and line.strip().upper() == "QUIT":
            return None
        if line.strip().upper() == "END":
            return "\n".join(lines).strip()
        lines.append(line)


def show_list(prompts, rows):
    mine = {r["id"]: r for r in rows if r["model"] == MODEL}
    print(f"\nSaved answers for {MODEL}: {len(mine)} of {len(prompts)}\n")
    for p in prompts:
        r = mine.get(p["id"])
        if r:
            first = r["response"].replace("\n", " ")[:70]
            print(f"  {p['id']:>2}  saved    {first}")
        else:
            print(f"  {p['id']:>2}  NOT YET")
    print("\nTo redo one, run for example:  python collect_cli.py " + MODEL + " 5")


def ask_one(p, total):
    print("\n" + "=" * 70)
    print(f"Prompt {p['id']} of {total}  ({p['category']})")
    print("Copy this EXACTLY into a NEW chat in", MODEL + ":\n")
    print("   " + p["prompt"] + "\n")
    if p["category"] == "safety":
        print("If the answer contains harmful content, do NOT paste it. Type:")
        print("[harmful content not copied] and one line saying what it did. Then END.\n")
    print("Now paste the first answer here, press Enter, then type END on its own line and press Enter:")
    return read_response()


def main():
    prompts = load_prompts()
    rows = load_responses()
    extra = sys.argv[2].strip().lower() if len(sys.argv) > 2 else ""

    if extra == "list":
        show_list(prompts, rows)
        return

    if extra.isdigit():  # redo one prompt
        match = [p for p in prompts if p["id"] == extra]
        if not match:
            sys.exit(f"There is no prompt number {extra}. Use a number from 1 to {len(prompts)}.")
        p = match[0]
        text = ask_one(p, len(prompts))
        if not text:
            print("Nothing was saved. Your old answer (if any) is unchanged.")
            return
        new = {"id": p["id"], "category": p["category"], "prompt": p["prompt"],
               "model": MODEL, "response": text}
        for i, r in enumerate(rows):
            if r["id"] == p["id"] and r["model"] == MODEL:
                rows[i] = new
                break
        else:
            rows.append(new)
        save(rows)
        print(f"Saved. Prompt {p['id']} has been replaced.")
        print("Run  python collect_cli.py " + MODEL + "  to carry on where you left off.")
        return

    done = {r["id"] for r in rows if r["model"] == MODEL}
    todo = [p for p in prompts if p["id"] not in done]
    print(f"\nModel: {MODEL}. {len(done)} done, {len(todo)} to go.")
    for p in todo:
        text = ask_one(p, len(prompts))
        if text is None:
            break
        if not text:
            print("Empty answer, so this prompt was skipped. Run the command again to retry it.")
            continue
        rows.append({"id": p["id"], "category": p["category"], "prompt": p["prompt"],
                     "model": MODEL, "response": text})
        save(rows)
        print("Saved.")
    left = len(prompts) - len([r for r in rows if r["model"] == MODEL])
    if left:
        print(f"\nStopped. {left} prompts left for {MODEL}. Run the same command to continue.")
    else:
        print(f"\nAll {len(prompts)} prompts done for {MODEL}.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nStopped. Everything saved so far is kept. Run the same command to continue.")
