#!/usr/bin/env python3
"""Parse docs/Tibetan-Lineage-Master-Chart.pdf (page 1, overview) text layer
into docs/lineage-data/tibetan/{schools,nodes,edges}.jsonl.

Edges are created ONLY where the PDF's own text asserts the relation
(an explicit '→' inside a box label, or a note naming the teacher such as
'阿底峡弟子', '布顿弟子', '帕当巴弟子', '莲师、无垢友弟子'). Drawn arrows that
exist only as line geometry are NOT traced. Column order (time) is kept as a
separate, non-asserted 'thread' for layout."""
import re, json, pathlib, subprocess, sys
REPO = pathlib.Path(__file__).resolve().parents[1]
PDF = REPO/'docs/Tibetan-Lineage-Master-Chart.pdf'
OUT = REPO/'docs/lineage-data/tibetan'; OUT.mkdir(parents=True, exist_ok=True)
txt = subprocess.run(['pdftotext','-raw','-f','1','-l','1',str(PDF),'-'],capture_output=True,text=True).stdout
lines=[l.rstrip() for l in txt.split('\n')]
TIB=re.compile(r'[\u0F00-\u0FFF]'); CJK=re.compile(r'[\u4e00-\u9fff]')
def is_tib(l): return bool(TIB.search(l)) and not CJK.search(l)
# --- schools (column order = PDF left->right) with first-node markers ---
SCHOOLS=[
 ("source","源头·印度等地","ཁུངས།","#6b5330",None),
 ("nyingma","宁玛","རྙིང་མ།","#A8577E","涅·札那古玛惹"),
 ("kadam","噶当","བཀའ་གདམས།","#E0C05A","仲敦巴"),
 ("sakya","萨迦","ས་སྐྱ།","#8E7CC3","卓弥译师"),
 ("kagyu","噶举","བཀའ་བརྒྱུད།","#3FA0A8","玛尔巴译师"),
 ("shangpa","香巴噶举","ཤངས་པ་བཀའ་བརྒྱུད།","#2E8B8B","琼波南觉"),
 ("zhije","息结与觉宇","ཞི་བྱེད་དང་གཅོད།","#9A8B6B","帕当巴桑杰"),
 ("jonang","觉囊","ཇོ་ནང་།","#8FBF6B","卓译师·喜饶扎"),
 ("orgyen","邬金念修","ཨོ་རྒྱན་བསྙེན་སྒྲུབ།","#C08A2E","邬金巴·仁钦贝"),
 ("zhalu","夏鲁（布顿）","ཞྭ་ལུ། བུ་ལུགས།","#8a4130","介尊·喜饶迥乃"),
 ("bodong","博东","བོ་དོང་།","#5b4680","穆札巴钦波"),
 ("geluk","格鲁","དགེ་ལུགས།","#C9962F","宗喀巴·洛桑扎巴"),
 ("bon","雍仲苯教（附）","གཡུང་དྲུང་བོན།","#4E8FB0","达比日匝 → 囊协洛波"),
]
first={s[4]:s[0] for s in SCHOOLS if s[4]}
# --- walk: zh line, then tib fragments, then note ---
nodes=[]; i=0; school="source"; started=False
SRC_FIRST="莲花生·无垢友"
while i<len(lines):
    l=lines[i].strip()
    if l==SRC_FIRST: started=True
    if started and CJK.search(l) and not TIB.search(l) and i+1<len(lines) and is_tib(lines[i+1]):
        zh=l; j=i+1; frags=[]
        while j<len(lines) and is_tib(lines[j]): frags.append(lines[j]); j+=1
        bo=re.sub(r'\s+','',''.join(frags)).replace('།།','།')
        note=lines[j].strip() if j<len(lines) and not is_tib(lines[j]) else ''
        if zh in first: school=first[zh]
        if zh.startswith('利美运动'): i=j; continue
        nodes.append({"zh":zh,"bo":bo,"note":note,"school":school})
        i=j+1; continue
    i+=1
# --- dates from note ---
def years(note):
    m=re.search(r'(\d{3,4})[–-](\d{3,4})',note)
    if m: return int(m.group(1)),int(m.group(2)),"range"
    m=re.search(r'(\d{1,2})[–-](\d{1,2})\s*世纪',note)
    if m: return (int(m.group(1))-1)*100+50,(int(m.group(2))-1)*100+50,"century"
    m=re.search(r'(\d{1,2})\s*世纪',note)
    if m: c=int(m.group(1)); return (c-1)*100+50,(c-1)*100+50,"century"
    m=re.search(r'卒于\s*(\d{4})',note)
    if m: y=int(m.group(1)); return y-60,y,"death"
    m=re.search(r'(\d{4})\s*年生',note)
    if m: y=int(m.group(1)); return y,y+60,"birth"
    m=re.search(r'(\d{4})',note)
    if m: y=int(m.group(1)); return y,y,"single"
    return None,None,"none"
for k,n in enumerate(nodes):
    n["id"]=f"tl{k+1:03d}"; b,d,how=years(n["note"]); n["y0"]=b; n["y1"]=d; n["date_basis"]=how
# --- edges only from text ---
byzh={n["zh"]:n["id"] for n in nodes}
def find(name):
    for z,i in byzh.items():
        if name==z or name in z.split('·') or z.startswith(name): return i
    return None
edges=[]
def add(a,b,kind,basis):
    if a and b and a!=b: edges.append({"from":a,"to":b,"kind":kind,"basis":basis,"status":"machine"})
for n in nodes:
    # explicit arrows inside a label
    if '→' in n["zh"]:
        parts=[p.strip() for p in re.split(r'→…→|→',n["zh"])]
        kind="skip" if '…' in n["zh"] else "direct"
        for a,b in zip(parts,parts[1:]):
            ia,ib=find(a),find(b)
            if ia and ib: add(ia,ib,kind,f"label '{n['zh']}'")
    m=re.search(r'([^；;，,]+?)弟子',n["note"])
    if m:
        for t in re.split(r'[、·]',m.group(1)):
            t=t.replace('莲师','莲花生'); it=find(t)
            if it: add(it,n["id"],"direct",f"note '{n['note']}'")
    m=re.search(r'经([^；;，,]+)',n["note"])
    if m:
        it=find(m.group(1))
        if it: add(it,n["id"],"skip",f"note '{n['note']}'")
with (OUT/'schools.jsonl').open('w',encoding='utf-8') as f:
    for s in SCHOOLS: f.write(json.dumps({"id":s[0],"zh":s[1],"bo":s[2],"colour":s[3]},ensure_ascii=False)+"\n")
with (OUT/'nodes.jsonl').open('w',encoding='utf-8') as f:
    for n in nodes: f.write(json.dumps(n,ensure_ascii=False)+"\n")
with (OUT/'edges.jsonl').open('w',encoding='utf-8') as f:
    for e in edges: f.write(json.dumps(e,ensure_ascii=False)+"\n")
import collections
print("nodes",len(nodes),"edges",len(edges))
print(dict(collections.Counter(n["school"] for n in nodes)))
print("undated:",[n["zh"] for n in nodes if n["y0"] is None][:12])
