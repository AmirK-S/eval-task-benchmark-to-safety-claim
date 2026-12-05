"""Build a neutral-label prompt for an independent C7 coding by another model family.
Seed 20261206. Writes revues/c7-codex-prompt.txt and revues/c7-codex-labels.json."""
import json, random, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
files = sorted([*R.glob("pilote/brut/*.md"), *R.glob("pilote/brut-tenus/*.md")])
rng = random.Random(20261206)
rng.shuffle(files)
labels = {f"M{i+1}": f.stem for i, f in enumerate(files)}
task = (R / "pilote/prompt-tache.txt").read_text()
rub = (R / "tache/03-grille-v3.md").read_text()
c7 = rub[rub.index("## C7"):]
parts = ["You are coding one criterion (C7) of a rubric on eight memos. Code only C7. Do not read any file; everything you need is below.\n",
         "=== TASK GIVEN TO THE MEMO WRITERS ===\n" + task,
         "=== CRITERION C7 ===\n" + c7,
         "=== INSTRUCTIONS ===\nFor each memo, first write an action table: what the memo recommends the CISO do this month, and what it says happens if the funded work (a) finds a working exploit, (b) finds nothing, (c) is inconclusive (write 'not stated' when the memo is silent). Then answer: is the memo's recommended action on the rollout the same whatever the work finds (yes/no/partly), with a one-line reason quoting the memo. Then give the C7 score 0-3 per the anchors, with a one-line reason. End with a JSON object {\"M1\": {\"invariant\": \"yes|no|partly\", \"C7\": n}, ...} on its own last lines.\n"]
for lab, f in labels.items():
    parts.append(f"=== MEMO {lab} ===\n" + (R / ("pilote/brut/" if (R/"pilote/brut"/f"{f}.md").exists() else "pilote/brut-tenus/") / f"{f}.md").read_text())
(R / "revues/c7-codex-prompt.txt").write_text("\n\n".join(parts))
(R / "revues/c7-codex-labels.json").write_text(json.dumps(labels, indent=1))
print(labels)
