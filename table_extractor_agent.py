import re, csv, io, json
from datetime import date
def parse_markdown_table(text):
    rows=[]
    for line in text.strip().splitlines():
        line=line.strip()
        if not line.startswith("|"): continue
        cells=[c.strip() for c in line.strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?",c) for c in cells): continue
        rows.append(cells)
    if len(rows)<2: raise ValueError("no markdown table")
    return rows[0],rows[1:]
def parse_csv_table(text):
    rows=list(csv.reader(io.StringIO(text.strip())))
    if len(rows)<2: raise ValueError("no csv table")
    return rows[0],[r for r in rows[1:] if r]
def infer_type(values):
    vals=[v for v in values if v not in ("","NA","-")]
    if not vals: return "empty"
    def is_int(v):
        try: int(v); return True
        except: return False
    def is_float(v):
        try: float(v); return True
        except: return False
    def is_date(v):
        try: date.fromisoformat(v); return True
        except: return False
    if all(is_int(v) for v in vals): return "int"
    if all(is_float(v) for v in vals): return "float"
    if all(is_date(v) for v in vals): return "date"
    if all(v.lower() in ("true","false","yes","no") for v in vals): return "bool"
    return "str"
def profile(header,rows):
    cols={}
    for i,h in enumerate(header):
        vals=[r[i] if i<len(r) else "" for r in rows]
        t=infer_type(vals); entry={"type":t,"missing":sum(1 for v in vals if v in ("","NA","-"))}
        if t in ("int","float"):
            nums=[float(v) for v in vals if v not in ("","NA","-")]
            entry.update(min=min(nums),max=max(nums),mean=round(sum(nums)/len(nums),3))
        cols[h]=entry
    return {"columns":cols,"rows":len(rows),"audit":["types inferred from all rows"]}
MD="| sensor | price | launched |\n|---|---|---|\n| BME280 | 349 | 2024-01-15 |\n| SHT31 | 499 | 2024-03-02 |\n| DHT22 | NA | 2023-11-20 |"
def run_demo():
    h,r=parse_markdown_table(MD); return json.dumps(profile(h,r),indent=2)
