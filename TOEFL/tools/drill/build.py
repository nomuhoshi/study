import json,re
SP='TOEFL/tools/drill/'
d=json.load(open('TOEFL/data/reading-log.json'))
recs=d if isinstance(d,list) else d['entries']
ZH=re.compile(r'[一-鿿]')
PAR=re.compile(r'[（(]([^（）()]*)[）)]')
def parse(om):
    segs=re.split(r'【[^】]*】',om)
    res=[]
    for sg in segs: res+=parse1(sg)
    return res
def parse1(om):
    om=om.replace('；',';')
    # remove balanced parens iteratively, collecting contents
    notes=[]
    def grab(m): notes.append(m.group(1)); return '\x00'+str(len(notes)-1)+'\x00'
    prev=None
    while prev!=om: prev=om; om=PAR.sub(grab,om)
    out=[]
    # cut at first full stop after entries
    stop=False
    for part in re.split(r';\s*',om):
        if stop: break
        part=part.strip()
        if not part: continue
        if '。' in part: part=part.split('。')[0]; stop=True
        mm=ZH.search(part)
        if not mm: continue
        head=part[:mm.start()]; tail=part[mm.start():]
        ids=[int(x) for x in re.findall(r'\x00(\d+)\x00',part)]
        head_notes=[notes[i] for i in re.findall(r'\x00(\d+)\x00',head) and [int(x) for x in re.findall(r'\x00(\d+)\x00',head)]]
        tail_notes=[notes[int(x)] for x in re.findall(r'\x00(\d+)\x00',tail)]
        head=re.sub(r'\x00\d+\x00','',head).strip()
        tail=re.sub(r'\x00\d+\x00','',tail).strip()
        cands=[c.strip() for c in re.split(r'[→➡️]+',head) if c.strip()]
        # spelling fix e.g. (应为 molars)
        for n in head_notes:
            f=re.search(r'应[为写]\s*([A-Za-z\- ]+)',n)
            if f: cands=[f.group(1).strip()]+cands
        fix=None
        for n in tail_notes+head_notes:
            f=re.search(r'(?:应为|应记|应写|更准确)[:：]?\s*“?([^”“，,;；。]*[\u4e00-\u9fff][^”“，,;；。]*)”?',n)
            if f and not re.search(r'[A-Za-z]{3}',f.group(1)): fix=f.group(1).strip()
        note='；'.join(n for n in tail_notes if n)
        if '没写' in tail: continue
        out.append(dict(c=cands,m=tail.strip(' ;。'),fix=fix,note=note))
    return out
def wpat(w):
    if w.endswith('ace') and '-' not in w: return re.escape(w[:-1])+r'(?:e|es|ed|ing)'   # trace 不要匹配 track
    if w.endswith(('ley','ky')) and '-' not in w: st=w[:-1]; return re.escape(st)+r'(?:y|ys|ies)'   # trolley 不要匹配 troller
    if len(w)>3 and w[-1] in 'ey' and '-' not in w: st=w[:-1]; return re.escape(st)+r'[a-z]{0,4}'
    return re.escape(w)+r'[a-z]{0,3}'
def mkpat(c):
    ws=c.split()
    return re.compile(r'(?<![A-Za-z])'+r'\s+'.join(wpat(w) if len(w)>2 else re.escape(w) for w in ws)+r'(?![A-Za-z])',re.I)
OVR={('2021 5-1','demographic'):'人口(统计)的',('2021 5-1','rural'):'乡村的',('2021 3-2','predominantly'):'主要地、占优势地',('2021 3-2','consume'):'吃掉',('2021 3-2','halted'):'被暂时中止'}
ALIAS={'gain traction':['traction']}
passages=[];items=[]
for r in recs:
    om=r.get('own_meanings')
    if not om or not r.get('text'): continue
    pid=f"{r['set']} {r['passage']}"
    text=r['text'].strip()
    ps=parse(om)
    for p_ in ps:
        for c_ in list(p_['c']):
            p_['c']+=ALIAS.get(c_.lower(),[])
    found=[]
    for k,p in enumerate(ps):
        spans=[]
        for c in p['c']:
            if c.startswith('-') or c.endswith('-') or len(c)<2: continue
            pat=mkpat(c)
            spans=[(m.start(),m.end()) for m in pat.finditer(text)]
            if spans: break
        if spans: found.append((k,p,spans))
    # assign non-overlapping, longest candidate first
    taken=[];marks=[]
    order=sorted(found,key=lambda x:-max(e-s for s,e in x[2]))
    keep=[]
    for k,p,spans in order:
        mine=[]
        for s,e in spans:
            if any(not(e<=a or s>=b) for a,b,_ in taken): continue
            taken.append((s,e,k)); mine.append((s,e))
        if mine: keep.append((k,p,mine))
    keep.sort(key=lambda x:x[2][0][0])
    base=len(items)
    for idx,(k,p,mine) in enumerate(keep):
        surf=text[mine[0][0]:mine[0][1]]
        fx=p['fix']
        ov=OVR.get((pid,surf.lower()))
        if ov: fx=ov
        items.append(dict(p=pid,s=surf,m=fx or p['m'],o=p['m'] if fx else '',n=p['note'],d=r.get('date') or '2026-11-01',spans=mine))
    passages.append(dict(id=pid,text=text,first=base,count=len(keep)))
from ipa import ipa as _ipa
for _it in items: _it['i']=_ipa(_it['s'])
json.dump(dict(passages=passages,items=items),open(SP+'data.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(passages),len(items))
for it in items:
    if it['o'] or it['n']: print(it['p'],it['s'],'|',it['m'],'|',it['o'],'|',it['n'][:50])
import collections
print(collections.Counter(it['p'] for it in items))
