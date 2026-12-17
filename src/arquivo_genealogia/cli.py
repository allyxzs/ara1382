import json, sys
from .core import archive, demo, grafico
from .server import serve

def main(argv=None):
    raw=list(sys.argv[1:] if argv is None else argv); args=[]; i=0
    while i<len(raw):
        if raw[i]=="--lang": i+=2; continue
        args.append(raw[i]); i+=1
    if not args:
        print("usage: ara1382 demo|archive <file>|grafico [path]|serve|--version"); return 0
    cmd=args[0]
    if cmd in ("--version","version"): print("ara1382 1.0.0")
    elif cmd=="demo": print(json.dumps(demo(),ensure_ascii=False,indent=2))
    elif cmd=="archive":
        if len(args)<2: print("missing file",file=sys.stderr); return 2
        with open(args[1],encoding="utf-8") as f: data=json.load(f)
        print(json.dumps(archive(data),ensure_ascii=False,indent=2))
    elif cmd=="grafico":
        if len(args)>1:
            with open(args[1],"w",encoding="utf-8") as f: f.write(grafico())
        else: sys.stdout.write(grafico())
    elif cmd=="serve": serve()
    else: print("unknown command",cmd,file=sys.stderr); return 2
    return 0
