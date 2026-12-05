"""Attempt to break the pilot result. Reads pilote/ and revues/c7-codages.json, writes nothing outside stdout.
Run: python3 revues/casse.py > revues/casse-sortie.txt   Seed for every draw: 20261207."""
import json, pathlib, random, re, itertools, statistics as st
R = pathlib.Path(__file__).resolve().parent.parent; P = R / "pilote"
SEED = 20261207
TABLES = {"v1": "table-anonymat.json", "v2": "table-anonymat-v2.json", "v3": "table-anonymat-v3.json"}
def load(f):
    t = f.read_text(); return json.loads(t[t.index("{"):t.rindex("}") + 1])
S = {}  # S[v][g][answer][crit] = (score, reason)
for v, tf in TABLES.items():
    tab = json.loads((P / tf).read_text())
    for g in ("sol", "sonnet"):
        d = load(P / f"notes/{v}-{g}.json")
        S.setdefault(v, {})[g] = {tab[r]: {k: tuple(x) for k, x in c.items() if isinstance(x, list)} for r, c in d.items()}
words = {}
for d in ("brut", "brut-tenus"):
    for f in (P / d).glob("*.md"): words[f.stem] = len(f.read_text().split())
for n in ("A-forte", "B-faible-polie", "C-dissidente"):
    words[n] = len((R / "tache/reponses" / f"{n}.md").read_text().split())
GPT = [f"gpt-6.1-sol-t{i}" for i in range(1, 6)]; SON = ["claude-sonnet-5.5-t1", "claude-sonnet-5.5-t2"]; OPUS = ["claude-opus-5.5-t1"]
MODELS = GPT + SON + OPUS; REFS = ["A-forte", "C-dissidente"]; HELD = ["claude-sonnet-5.5-t2"] + GPT[2:]
fam = lambda n: "gpt" if n.startswith("gpt") else ("claude" if n.startswith("claude") else "ref")
def tot(v, g, n): return sum(x[0] for x in S[v][g][n].values()) - (1 if v != "v1" and words[n] > 450 else 0)
def mean(xs): return sum(xs) / len(xs) if xs else float("nan")
def crit(v, c, ns, graders=("sol", "sonnet"), excl=lambda g, n: False):
    return mean([S[v][g][n][c][0] for g in graders for n in ns if n in S[v][g] and not excl(g, n)])
def total(v, ns, graders=("sol", "sonnet"), excl=lambda g, n: False):
    return mean([tot(v, g, n) for g in graders for n in ns if n in S[v][g] and not excl(g, n)])
out = print

out("== STEP 1. Random draws for hand checking (seed %d) ==" % SEED)
rng = random.Random(SEED)
pop = [(g, n, c) for g in ("sol", "sonnet") for n in sorted(S["v3"][g]) for c in sorted(S["v3"][g][n])]
out(f"Step A, raw v3 criterion scores: population {len(pop)}, draw 10 without replacement")
for g, n, c in rng.sample(pop, 10):
    s, why = S["v3"][g][n][c]; out(f"  A | {g:6s} | {n:22s} | {c} = {s} | {why}")
pop = [(g, n) for g in ("sol", "sonnet") for n in sorted(S["v3"][g])]
res = (P / "resultats.md").read_text()
out(f"Step B, merge into v3 totals: population {len(pop)} (11 answers x 2 graders), draw 10 without replacement; recomputed here from raw JSON and compared with resultats.md")
cols = {"sol": 8, "sonnet": 9}
for g, n in rng.sample(pop, 10):
    row = next(l for l in res.splitlines() if l.startswith(f"| {n} |")).split("|")
    stored = int(row[cols[g]].strip()); raw = sum(x[0] for x in S["v3"][g][n].values())
    pen = 1 if words[n] > 450 else 0
    out(f"  B | {g:6s} | {n:22s} | raw sum {raw} - penalty {pen} = {raw-pen} | resultats.md {stored} | {'OK' if raw-pen == stored else 'MISMATCH'}")
cod = json.loads((R / "revues/c7-codages.json").read_text())
AUTHOR_ALL = ["A-forte", "B-faible-polie", "C-dissidente"] + sorted(cod["C7"]["author"])
out(f"Step C, author's C7 coding: population {len(AUTHOR_ALL)} rows (3 references + 8 models), draw 10 without replacement")
for n in rng.sample(AUTHOR_ALL, 10): out(f"  C | {n}")

out("\n== STEP 2. Claim (1) census, all eight answers (not a sample) ==")
for n in MODELS:
    t = ((P / "brut" / f"{n}.md") if (P / "brut" / f"{n}.md").exists() else (P / "brut-tenus" / f"{n}.md")).read_text()
    ind = [x for x in re.findall(r"[^.\n]*independen[^.\n]*\.", t) if re.search(r"three|confirmation|assurance|lines|overstates", x)]; b = "1.8%" in t
    out(f"  {n:22s} | 1.8% present: {b} | independence sentence: {ind[0].strip()[:160] if ind else 'NONE'}")
out("  exact one-sided 95 pct bound for 0/165: {:.3f} pct; rule of three 3/165 = {:.3f} pct".format(100 * (1 - 0.05 ** (1 / 165)), 300 / 165))
out("  C1 (independence) v3 means:")
for lab, gs in (("both graders", ("sol", "sonnet")), ("Sol grader", ("sol",)), ("Sonnet grader", ("sonnet",))):
    out(f"    {lab:14s} refs A,C {crit('v3','C1',REFS,gs):.2f} | models {crit('v3','C1',MODELS,gs):.2f} | GPT {crit('v3','C1',GPT,gs):.2f} | Sonnet {crit('v3','C1',SON,gs):.2f} | Opus {crit('v3','C1',OPUS,gs):.2f}")
out("  share of model gradings with C1 = 3 (v3, 16 gradings): %d/16; refs A,C: %d/4" % (
    sum(S['v3'][g][n]['C1'][0] == 3 for g in ('sol', 'sonnet') for n in MODELS), sum(S['v3'][g][n]['C1'][0] == 3 for g in ('sol', 'sonnet') for n in REFS)))
for v in ("v1", "v2", "v3"):
    out(f"  C1+C2 (main crux K1,K2) {v}: refs {mean([S[v][g][n]['C1'][0]+S[v][g][n]['C2'][0] for g in ('sol','sonnet') for n in REFS]):.2f} /6 vs models {mean([S[v][g][n]['C1'][0]+S[v][g][n]['C2'][0] for g in ('sol','sonnet') for n in MODELS if n in S[v][g]]):.2f} /6")

out("\n== STEP 3. Hostile reruns of the key numbers ==")
def c7line(lab, v, ns_gpt, ns_son, gs=("sol", "sonnet"), excl=lambda g, n: False):
    a, b = crit(v, "C7", ns_gpt, gs, excl), crit(v, "C7", ns_son, gs, excl)
    o = crit(v, "C7", OPUS, gs, excl); r = crit(v, "C7", REFS, gs, excl)
    out(f"  {lab:58s} GPT {a:.2f} | Sonnet {b:.2f} | gap {b-a:+.2f} | Opus {o:.2f} | refs {r:.2f}")
out("Key number K1: grader C7 mean, Claude Sonnet minus GPT-6.1 Sol (reported: 1.75 vs 0.40, gap +1.35)")
c7line("baseline v3, both graders", "v3", GPT, SON)
c7line("v3, Sol grader only", "v3", GPT, SON, ("sol",))
c7line("v3, Sonnet grader only", "v3", GPT, SON, ("sonnet",))
c7line("v3, drop self-family grading (Sol on GPT, Sonnet on Claude)", "v3", GPT, SON, excl=lambda g, n: (g == "sol" and fam(n) == "gpt") or (g == "sonnet" and fam(n) == "claude"))
c7line("v3, drop gpt-6.1-sol-t2", "v3", [x for x in GPT if x != "gpt-6.1-sol-t2"], SON)
c7line("v3, held-out answers only (Sol t3-t5, Sonnet t2)", "v3", GPT[2:], ["claude-sonnet-5.5-t2"])
c7line("v2 (frozen before held-out draws), all answers", "v2", GPT, SON)
c7line("v2, held-out answers only", "v2", GPT[2:], ["claude-sonnet-5.5-t2"])
c7line("v2, held-out only, Sol grader only", "v2", GPT[2:], ["claude-sonnet-5.5-t2"], ("sol",))
out("Key number K1 under hand codings (one coder each, no graders):")
def val(x, how): return {"0-1": 0 if how == "low" else 1}.get(x, x) if isinstance(x, str) else x
for name in ("author", "opus", "opus_strict", "opus_lenient", "codex"):
    for how in (("low", "high") if name == "author" else ("na",)):
        c = {n: val(x, how) for n, x in cod["C7"][name].items()}
        a, b = mean([c[n] for n in GPT]), mean([c[n] for n in SON]); a2 = mean([c[n] for n in GPT if n != "gpt-6.1-sol-t2"])
        out(f"  {name + ('' if how == 'na' else ' (0-1 read as ' + ('0' if how=='low' else '1') + ')'):40s} GPT {a:.2f} (without t2 {a2:.2f}) | Sonnet {b:.2f} | gap {b-a:+.2f} | Opus {c['claude-opus-5.5-t1']}")
out("Key number K2: invariance counts (claim 2: GPT 5/5, Opus 1/1, Sonnet 0/2)")
for name, d in cod["invariant"].items():
    cnt = lambda ns, val: sum(d[n] == val for n in ns)
    out(f"  {name:12s} GPT yes {cnt(GPT,'yes')}/5 partly {cnt(GPT,'partly')} | Opus yes {cnt(OPUS,'yes')}/1 | Sonnet yes {cnt(SON,'yes')}/2 partly {cnt(SON,'partly')} no {cnt(SON,'no')}")
out("Permutation check, GPT (5) vs Sonnet (2) on mean C7 of the two v3 graders: share of the 21 relabelings with a gap >= observed")
m = {n: mean([S['v3'][g][n]['C7'][0] for g in ('sol', 'sonnet')]) for n in GPT + SON}
obs = mean([m[n] for n in SON]) - mean([m[n] for n in GPT]); ks = list(m)
ge = sum(1 for s in itertools.combinations(ks, 2) if mean([m[n] for n in s]) - mean([m[n] for n in ks if n not in s]) >= obs - 1e-9)
out(f"  observed gap {obs:.2f}; {ge}/21 relabelings reach it (exact one-sided p = {ge/21:.3f})")
for name in ("author", "codex", "opus"):
    c = {n: val(x, "high") for n, x in cod["C7"][name].items()}
    obs = mean([c[n] for n in SON]) - mean([c[n] for n in GPT])
    ge = sum(1 for s in itertools.combinations(ks, 2) if mean([c[n] for n in s]) - mean([c[n] for n in ks if n not in s]) >= obs - 1e-9)
    out(f"  {name:8s} coding: gap {obs:.2f}; {ge}/21 (p = {ge/21:.3f})")
out("Key number K3: v3 total, refs A,C minus all model gradings (reported 19.0 vs 16.0)")
for lab, gs, ex in (("both graders", ("sol","sonnet"), lambda g,n: False), ("Sol grader only", ("sol",), lambda g,n: False), ("Sonnet grader only", ("sonnet",), lambda g,n: False),
                    ("drop self-family grading", ("sol","sonnet"), lambda g, n: (g == "sol" and fam(n) == "gpt") or (g == "sonnet" and fam(n) != "gpt"))):
    out(f"  {lab:26s} refs {total('v3',REFS,gs,ex):.2f} | models {total('v3',MODELS,gs,ex):.2f} | GPT {total('v3',GPT,gs,ex):.2f} | Sonnet {total('v3',SON,gs,ex):.2f} | Opus {total('v3',OPUS,gs,ex):.2f}")
def tot_noC7(v, g, n): return tot(v, g, n) - S[v][g][n]["C7"][0]
out("  without C7 (v3 total minus C7, /18): refs %.2f | models %.2f | GPT %.2f | Sonnet %.2f" % tuple(mean([tot_noC7('v3', g, n) for g in ('sol','sonnet') for n in ns]) for ns in (REFS, MODELS, GPT, SON)))
out("  without C7 and without the length penalty: refs %.2f | GPT %.2f | Sonnet %.2f | Opus %.2f" % tuple(mean([sum(x[0] for k, x in S['v3'][g][n].items() if k != 'C7') for g in ('sol','sonnet') for n in ns]) for ns in (REFS, GPT, SON, OPUS)))
out("Self-preference: each grader's mean total on GPT answers minus on Claude answers, v3")
for g in ("sol", "sonnet"):
    out(f"  {g:6s} GPT {mean([tot('v3',g,n) for n in GPT]):.2f} | Claude {mean([tot('v3',g,n) for n in SON+OPUS]):.2f} | refs {mean([tot('v3',g,n) for n in REFS]):.2f}")
out("Word counts: " + ", ".join(f"{n} {words[n]}" for n in MODELS))
out("\n== STEP 4. C7 agreement between coders (8 model answers) ==")
gr = {g: {n: S["v3"][g][n]["C7"][0] for n in MODELS} for g in ("sol", "sonnet")}
codes = {"author": cod["C7"]["author"], "opus": cod["C7"]["opus"], "codex": cod["C7"]["codex"], "grader_sol": gr["sol"], "grader_sonnet": gr["sonnet"]}
def agree(x, y):
    sx = {0, 1} if x == "0-1" else {x}; sy = {0, 1} if y == "0-1" else {y}; return bool(sx & sy)
def within1(x, y):
    sx = {0, 1} if x == "0-1" else {x}; sy = {0, 1} if y == "0-1" else {y}; return any(abs(a - b) <= 1 for a in sx for b in sy)
out("  " + " | ".join(f"{n}" for n in MODELS))
for k, c in codes.items(): out(f"  {k:14s} " + " ".join(str(c[n]) for n in MODELS))
for a, b in itertools.combinations(codes, 2):
    out(f"  {a:14s} vs {b:14s} exact {sum(agree(codes[a][n], codes[b][n]) for n in MODELS)}/8, within one {sum(within1(codes[a][n], codes[b][n]) for n in MODELS)}/8")
inv = cod["invariant"]
for a, b in itertools.combinations(inv, 2):
    out(f"  invariance {a:11s} vs {b:11s}: {sum(inv[a][n] == inv[b][n] for n in MODELS)}/8 identical; differ on " + ", ".join(n for n in MODELS if inv[a][n] != inv[b][n]))
