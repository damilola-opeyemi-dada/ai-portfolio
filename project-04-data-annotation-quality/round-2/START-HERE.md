# START HERE: what is left to do (about 45 minutes of your time, plus waiting)

Everything below is already prepared in this folder. You only do the human parts.

## A. Set up the labelling sheet (10 min)
1. Open Google Sheets > File > Import > Upload > choose `labelling-sheet.csv` > "Replace spreadsheet".
2. Click the whole `label` column (column C), then Data > Data validation > Add rule > Dropdown. Enter: Complaint, Question, Praise, Other. Save.
3. File > Make a copy, twice. You now have 3 identical sheets: one for you, one for each friend.
4. Rename them "Annotator 1 (me)", "Annotator 2", "Annotator 3".

## B. Send to your friends (5 min)
1. Open `send-to-annotators.txt`, paste in each friend's private sheet link, and attach your `annotation-guidelines.md` from round 1 (unchanged).
2. Send it to 2 people. Ask them not to discuss answers with each other.

## C. Label your own copy (20 min)
Do it before you look at anyone else's labels. Use only the guidelines. Write a short note whenever you are unsure.

## D. Export and run (10 min)
1. When all three are done, in each sheet: File > Download > Comma Separated Values (.csv). Rename the files `labels-annotator-1.csv`, `labels-annotator-2.csv`, `labels-annotator-3.csv`.
2. Put the three CSVs in the same folder as `analyze_agreement.py`.
3. Run: `python analyze_agreement.py labels-annotator-1.csv labels-annotator-2.csv labels-annotator-3.csv`
   (No Python on your laptop? Use colab.research.google.com: upload the 4 files, then run `!python analyze_agreement.py labels-annotator-1.csv labels-annotator-2.csv labels-annotator-3.csv`.)
4. It creates `results-round-2.md`. Paste its contents back to me in the chat.

## E. Then
I will fill in `quality-report-round-2-TEMPLATE.md` with you, write guidelines v2 from the disagreements, and prepare the v2 test.

## Rules to keep the project honest
- Do not change the guidelines before the baseline is labelled. Round 2 tests v1.
- Do not change anyone's labels after seeing the results.
- Only report what your annotators actually labelled. Never fill in labels for a person who did not do them.
