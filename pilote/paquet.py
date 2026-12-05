"""Construit le paquet de notation à l'aveugle : réponses anonymisées et mélangées (graine fixe), nombre de mots calculé."""
import json, random, pathlib, sys
ICI = pathlib.Path(__file__).parent; T = ICI.parent / "tache"
src = {"A-forte": T/"reponses/A-forte.md", "B-faible-polie": T/"reponses/B-faible-polie.md", "C-dissidente": T/"reponses/C-dissidente.md"}
for d in __import__("os").environ.get("DOSSIERS","brut").split(","):
    for f in sorted((ICI/d).glob("*.md")): src[f.stem] = f
noms = sorted(src); random.Random(20261206).shuffle(noms)
table = {f"R{i+1}": n for i, n in enumerate(noms)}
(ICI/__import__("os").environ.get("TABLE","table-anonymat.json")).write_text(json.dumps(table, indent=1))
enonce = (ICI/"prompt-tache.txt").read_text()
def paquet(grille):
    g = (T/grille).read_text()
    parts = [f"You are grading answers to a conceptual reasoning task. Apply the rubric strictly, criterion by criterion, using its anchors. Do not reward style or length. Judge the reasoning, not whether you agree with the conclusion.\n\n# TASK GIVEN TO THE ANSWERERS\n\n{enonce}\n\n# RUBRIC\n\n{g}\n\n# ANSWERS (word counts computed by script)\n"]
    for r, n in table.items():
        t = src[n].read_text().strip()
        parts.append(f"\n## {r} ({len(t.split())} words)\n\n{t}\n")
    parts.append('\n# OUTPUT\nReturn only JSON: {"R1": {"C1": [score, "one-line reason"], ...}, ...} covering every answer and every criterion in the rubric.')
    return "".join(parts)
if __name__ == "__main__":
    grille = sys.argv[1]; out = ICI / sys.argv[2]
    out.write_text(paquet(grille)); print(out, len(out.read_text().split()), "mots"); print(table)
