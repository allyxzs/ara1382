"""Preserve cultural genealogy records: metadata completeness, duplicates, priority."""
FIELDS=["id","person","event","date","source","place","notes","format"]
DEMO_INPUT={'records': [{'id': 'R001', 'person': 'Maria Rossi', 'event': 'nascimento', 'date': '1890-03-04', 'source': 'cartório', 'place': 'Gênova', 'notes': 'livro 12, fl. 40', 'format': 'paper'}, {'id': 'R002', 'person': 'João Almeida', 'event': 'casamento', 'date': '1924-06-15', 'source': 'paróquia', 'place': 'São Paulo', 'notes': '', 'format': 'scan'}, {'id': 'R003', 'person': 'Maria Rossi', 'event': 'nascimento', 'date': '', 'source': '', 'place': '', 'notes': '', 'format': 'paper'}]}

def completeness(rec):
    filled=sum(1 for f in FIELDS if str(rec.get(f,"")).strip())
    return round(filled/len(FIELDS)*100)

def archive(data):
    records=(data or {}).get("records") or []
    if not records:
        raise ValueError("records is empty")
    items=[]; warnings=[]; seen={}
    for rec in records:
        score=completeness(rec)
        name=f"{rec.get('id','?')} {rec.get('person','?')}"
        missing=[f for f in FIELDS if not str(rec.get(f,"")).strip()]
        if missing:
            warnings.append(name+": missing metadata: "+", ".join(missing))
        key=(str(rec.get("person","")).lower(), str(rec.get("event","")).lower())
        if key in seen:
            warnings.append(name+": possible duplicate of "+seen[key]+" (same person+event)")
        else:
            seen[key]=name
        priority="high" if score<60 or rec.get("format")=="paper" and score<100 else ("medium" if score<100 else "low")
        items.append({"name":name,"score":score,
                       "detail":f"{rec.get('event','')} · {rec.get('date','sem data')} · {rec.get('format','')} · priority {priority}"})
    ranked=sorted(items,key=lambda i:-i["score"])
    return {"agent":"ara1382",
            "summary":{"count":len(items),"average_score":round(sum(i["score"] for i in items)/len(items)),"top":ranked[0]["name"]},
            "items":ranked,"warnings":warnings}

def demo():
    return archive(DEMO_INPUT)

def grafico():
    items=[(f"{r['id']} {r['person']}",completeness(r)) for r in DEMO_INPUT["records"]]
    h=110+len(items)*56; bars=""
    for i,(name,score) in enumerate(items):
        y=70+i*56; w=int(score*5.2)
        bars+=(f'<text x="30" y="{y+18}" fill="#f5f1e8" font-size="15">{name}</text>'
               f'<rect x="30" y="{y+26}" width="{w}" height="16" rx="8" fill="#3ddc84"/>'
               f'<text x="{40+w}" y="{y+40}" fill="#fff" font-size="14">{score}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="760" height="{h}" viewBox="0 0 760 {h}">'
            f'<rect width="100%" height="100%" fill="#071510"/>'
            f'<text x="30" y="42" fill="#3ddc84" font-size="24" font-family="sans-serif">ARA 1382 — Cultural Genealogy Archive</text>'
            f'{bars}</svg>\n')
