"""Run prompts on a model through OpenRouter. Usage: or.py MODEL OUTDIR PREFIX N promptfile [promptfile...]"""
import json,os,sys,urllib.request,pathlib,concurrent.futures as cf
model,outdir,prefix,n=sys.argv[1],pathlib.Path(sys.argv[2]),sys.argv[3],int(sys.argv[4]); outdir.mkdir(parents=True,exist_ok=True)
def call(job):
    pf,t=job; out=outdir/f"{prefix}-{pathlib.Path(pf).stem}-t{t}.md"
    if out.exists() and out.stat().st_size: return 0
    body=json.dumps({"model":model,"messages":[{"role":"user","content":pathlib.Path(pf).read_text()}],"max_tokens":6000,"usage":{"include":True}}).encode()
    req=urllib.request.Request("https://openrouter.ai/api/v1/chat/completions",body,{"content-type":"application/json","authorization":"Bearer "+os.environ["OPENROUTER_API_KEY"]})
    for _ in range(3):
        try:
            d=json.load(urllib.request.urlopen(req,timeout=300)); txt=d["choices"][0]["message"]["content"] or ""
            if txt.strip(): out.write_text(txt); return d.get("usage",{}).get("cost",0) or 0
        except Exception as e: err=e
    print("FAIL",out.name,file=sys.stderr); return 0
jobs=[(pf,t) for pf in sys.argv[5:] for t in range(1,n+1)]
with cf.ThreadPoolExecutor(8) as ex: print("cost $",round(sum(ex.map(call,jobs)),3))
