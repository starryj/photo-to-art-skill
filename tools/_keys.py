import json,sys
d=json.load(open(sys.argv[1],encoding="utf-8"))
def walk(o,p="",depth=0):
    if depth>1: return
    if isinstance(o,dict):
        for k,v in o.items():
            t=type(v).__name__
            print(f"{p}{k}: {t}" + (f" len={len(v)}" if isinstance(v,(list,dict)) else ""))
            if depth<1 and isinstance(v,(dict,list)): walk(v,p+k+".",depth+1)
    elif isinstance(o,list) and o:
        print(f"{p}[0]: {type(o[0]).__name__}")
walk(d)
