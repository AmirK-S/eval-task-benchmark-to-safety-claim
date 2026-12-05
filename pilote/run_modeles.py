"""Passe la tâche à deux modèles de pointe hors Claude, deux tirages chacun. Sorties brutes dans brut/."""
import json, os, subprocess, sys, time, urllib.request, pathlib
ICI = pathlib.Path(__file__).parent
PROMPT = (ICI / "prompt-tache.txt").read_text()
BRUT = ICI / __import__("os").environ.get("DOSSIER","brut"); BRUT.mkdir(exist_ok=True)

def gemini(modele, texte):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{modele}:generateContent?key={os.environ['GEMINI_API_KEY']}"
    corps = json.dumps({"contents": [{"role": "user", "parts": [{"text": texte}]}]}).encode()
    req = urllib.request.Request(url, corps, {"content-type": "application/json"})
    d = json.load(urllib.request.urlopen(req, timeout=600))
    return "".join(p.get("text", "") for p in d["candidates"][0]["content"]["parts"]), d.get("modelVersion", modele)

def sol(texte, sortie):
    vide = pathlib.Path("/private/tmp/claude-501/vide"); vide.mkdir(exist_ok=True)
    subprocess.run(["codex", "exec", "--skip-git-repo-check", "--ephemeral", "-s", "read-only", "-m", "gpt-6.1-sol",
                    "-C", str(vide), "-o", str(sortie), texte], stdin=subprocess.DEVNULL, check=True,
                   capture_output=True, timeout=1200)
    return sortie.read_text(), "gpt-6.1-sol (codex exec)"

def claude(modele, texte, sortie):
    vide = ICI / "vide"; vide.mkdir(exist_ok=True)
    r = subprocess.run(["claude", "-p", "--model", modele, "--tools", "", "--setting-sources", "", "--no-session-persistence", texte],
                       cwd=vide, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=1200, check=True)
    sortie.write_text(r.stdout); return r.stdout, f"{modele} (claude -p, sans outils)"

if __name__ == "__main__":
    journal = []
    for tirage in [int(x) for x in __import__("os").environ.get("TIRAGES","1,2").split(",")]:
        for nom in sys.argv[1:] or ["gemini-4-argon", "gpt-6.1-sol"]:
            f = BRUT / f"{nom}-t{tirage}.md"
            if f.exists(): continue
            t0 = time.time()
            if nom.startswith("gemini"):
                txt, version = gemini(nom, PROMPT); f.write_text(txt)
            elif nom.startswith("claude"):
                txt, version = claude(nom, PROMPT, f)
            else:
                txt, version = sol(PROMPT, f)
            journal.append({"fichier": f.name, "modele": version, "tirage": tirage,
                            "date_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "secondes": round(time.time()-t0), "mots": len(txt.split())})
            print(journal[-1], flush=True)
    with open(ICI / "journal-runs.jsonl", "a") as j:
        for l in journal: j.write(json.dumps(l, ensure_ascii=False) + "\n")
