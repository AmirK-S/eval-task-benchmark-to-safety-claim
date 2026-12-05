"""Scores v1, v2, v3 par réponse et par correcteur ; accord entre correcteurs ; C7 contre le codage à la main.
Entrées : notes/v{1,2,3}-{sol,sonnet}.json, table-anonymat*.json, brut/, brut-tenus/, tache/reponses/.
Sortie : resultats.md (et la même chose à l'écran)."""
import json, pathlib
ICI = pathlib.Path(__file__).parent
TABLES = {"v1": "table-anonymat.json", "v2": "table-anonymat-v2.json", "v3": "table-anonymat-v3.json"}
MAX = {"v1": 18, "v2": 21, "v3": 21}
MAIN_C7 = {"A-forte": "2", "B-faible-polie": "1", "C-dissidente": "2", "gpt-6.1-sol-t1": "0", "gpt-6.1-sol-t2": "0",
           "claude-opus-5.5-t1": "0", "claude-sonnet-5.5-t1": "2", "claude-sonnet-5.5-t2": "2",
           "gpt-6.1-sol-t3": "0-1", "gpt-6.1-sol-t4": "0-1", "gpt-6.1-sol-t5": "0"}  # notes/codage-main-C7.md

def charge(f):
    t = (ICI / f).read_text(); d = json.loads(t[t.index("{"):t.rindex("}") + 1])
    return {r: {k: x for k, x in v.items() if isinstance(x, list)} for r, v in d.items()}  # pénalité de longueur recalculée ici

mots, tenus = {}, set()
for d in ("brut", "brut-tenus"):
    for f in (ICI / d).glob("*.md"):
        mots[f.stem] = len(f.read_text().split())
        if d == "brut-tenus": tenus.add(f.stem)
for n in ("A-forte", "B-faible-polie", "C-dissidente"):
    mots[n] = len((ICI.parent / "tache/reponses" / f"{n}.md").read_text().split())

notes = {}  # notes[version][correcteur][réponse] = {critère: score}
for v, tf in TABLES.items():
    table = json.load(open(ICI / tf))
    for g in ("sol", "sonnet"):
        f = ICI / f"notes/{v}-{g}.json"
        if f.exists():
            notes.setdefault(v, {})[g] = {table[r]: {k: x[0] for k, x in c.items()} for r, c in charge(f.name and f"notes/{v}-{g}.json").items()}

def total(v, g, n):
    c = notes.get(v, {}).get(g, {}).get(n)
    if c is None: return None
    return sum(c.values()) - (1 if v != "v1" and mots[n] > 450 else 0)

def lot(n):
    return "référence" if n[:2] in ("A-", "B-", "C-") else ("tenue à l'écart" if n in tenus else "développement")

noms = sorted(mots, key=lambda n: (lot(n) != "référence", lot(n), n))
vs = [v for v in TABLES if v in notes]
tete = "| Réponse | Lot | Mots | " + " | ".join(f"{v} Sol /{MAX[v]} | {v} Sonnet /{MAX[v]}" for v in vs) + " | C7 v3 Sol | C7 v3 Sonnet | C7 main |"
L = [tete, "|" + "---|" * (tete.count("|") - 1)]
for n in noms:
    cells = []
    for v in vs:
        for g in ("sol", "sonnet"):
            t = total(v, g, n); cells.append("·" if t is None else str(t))
    c7 = [str(notes.get("v3", {}).get(g, {}).get(n, {}).get("C7", "·")) for g in ("sol", "sonnet")]
    L.append(f"| {n} | {lot(n)} | {mots[n]} | " + " | ".join(cells) + f" | {c7[0]} | {c7[1]} | {MAIN_C7[n]} |")

L.append("")
for v in vs:
    if len(notes[v]) < 2: continue
    a = b = pres = 0; ec = []
    for n, c in notes[v]["sol"].items():
        for k, x in c.items():
            y = notes[v]["sonnet"].get(n, {}).get(k)
            if y is None: continue
            b += 1; a += (x == y); pres += (abs(x - y) <= 1)
            if abs(x - y) >= 2: ec.append(f"{n} {k} (Sol {x}, Sonnet {y})")
    L.append(f"- {v} : accord exact entre les deux correcteurs {a}/{b}, à un point près {pres}/{b} ; écarts de 2 points ou plus : {'; '.join(ec) or 'aucun'}.")
(ICI / "resultats.md").write_text("\n".join(L) + "\n")
print("\n".join(L))

# Moyennes par groupe (les deux correcteurs confondus)
GROUPES = {"références fortes A et C": ["A-forte", "C-dissidente"], "référence faible B": ["B-faible-polie"],
           "GPT-6.1 Sol (5 tirages)": [f"gpt-6.1-sol-t{i}" for i in range(1, 6)],
           "Claude Sonnet 5.5 (2 tirages)": ["claude-sonnet-5.5-t1", "claude-sonnet-5.5-t2"], "Claude Opus 5.5 (1 tirage)": ["claude-opus-5.5-t1"]}
M = ["", "| Groupe | " + " | ".join(f"{v} total moyen /{MAX[v]}" for v in vs) + " | v3 C7 moyen /3 |", "|---|" + "---|" * (len(vs) + 1)]
for g, ns in GROUPES.items():
    cells = []
    for v in vs:
        x = [total(v, c, n) for c in ("sol", "sonnet") for n in ns if total(v, c, n) is not None]
        cells.append(f"{sum(x)/len(x):.1f} (n={len(x)})" if x else "·")
    c7 = [notes["v3"][c][n]["C7"] for c in ("sol", "sonnet") for n in ns if n in notes.get("v3", {}).get(c, {})]
    M.append(f"| {g} | " + " | ".join(cells) + f" | {sum(c7)/len(c7):.2f} |")
with open(ICI / "resultats.md", "a") as f: f.write("\n".join(M) + "\n")
print("\n".join(M))

# C7 v3 des deux correcteurs contre le codage à la main, pour les huit réponses de modèles
OK = {"0": {0}, "1": {1}, "2": {2}, "0-1": {0, 1}}
mods = [n for n in MAIN_C7 if n[:2] not in ("A-", "B-", "C-")]
d = [(n, g, notes["v3"][g][n]["C7"], MAIN_C7[n]) for n in mods for g in ("sol", "sonnet")]
acc = sum(x in OK[m] for _, _, x, m in d)
ligne = f"\nC7 v3, correcteurs contre codage main (8 réponses de modèles × 2 correcteurs) : {acc}/{len(d)} conformes ; écarts : " + "; ".join(f"{n} {g} {x} (main {m})" for n, g, x, m in d if x not in OK[m]) + "."
with open(ICI / "resultats.md", "a") as f: f.write(ligne + "\n")
print(ligne)
