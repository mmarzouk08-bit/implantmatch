# ACE Surgical Supply entries, Stage 2 group 2: legacy brand, FDA records only (Max, 2026-11-29).
# Source: FDA 510(k) K102981 summary (2010), ACE Surgical iMARK Internal Hexagon Dental Implant System.
# The summary names the system and its internal hex connection but no platforms, diameters or part numbers,
# so no platforms and no instruments are entered.
import json,re
SRC={x['id']:x for x in json.load(open('data/entries/sources.json'))}
_pc={}
def pages(src):
    if src not in _pc:
        out={}
        for f in (SRC[src]['textFile'],SRC[src]['textFile'].replace('.txt','.raw.txt')):
            try: t=open(f).read()
            except FileNotFoundError: continue
            p=re.split(r'=====\[PAGE (\d+)\]=====',t)
            for i in range(1,len(p),2): out[int(p[i])]=out.get(int(p[i]),'')+' ¦ '+re.sub(r'\s+',' ',p[i+1])
        _pc[src]=out
    return _pc[src]
def find(src,s):
    for pg,tx in sorted(pages(src).items()):
        if s in tx: return pg
    raise SystemExit(f'"{s}" not found in {src}')
def C(src,q,**kw): return dict(src=src,page=find(src,q),quote=q,**kw)
K='src-g2-ace-03'; M='ACE Surgical Supply'
conns=[dict(id='conn-ace-imark',name='ACE iMARK internal hex',type='internal-hex',
  claim=C(K,'The self tapping internal hex implant features tapered external thread geometry',
    note='FDA 510(k) K102981 summary (2010), device description. No connection dimensions are given.'))]
systems=[dict(id='sys-ace-imark',manufacturer=M,line='iMARK Internal Hexagon Dental Implant System',productStatus='discontinued-still-restored',level='bone-level',connectionId='conn-ace-imark',
  claims=[C(K,'Device Trade Name: ACE Surgical iMARKTM Internal Hexagon Dental Implant',ready=False,note='Regulator copy, 2010: shows the system existed. Its status is NOT sourced: no document says ACE implants are still sold or that parts are still available. Max says ACE Surgical is now ACE Southern (Henry Schein) and does not appear to make implants. Entered as discontinued-still-restored only because the site has no "legacy" status; do not read it as "parts available".'),
          C(K,'Internal Hexagon Dental Implant System is compatible with Zimmer@',rel='third-party',ready=False,
            extraSrc=[C(K,'Tapered Screw Vent prosthetics cleared under K01 1028.')],
            note='ACE\'s own statement in its 510(k) that iMARK is compatible with Zimmer Tapered Screw Vent prosthetics (cleared under K011028). This is ACE\'s claim about Zimmer\'s parts; no Zimmer parts are fitted to iMARK here. "Zimmer@" is the OCR of "Zimmer®".')],
  notes='Legacy. The 510(k) summary names no platforms, diameters or part numbers, so no platforms or parts are entered. The other ACE records in the source set (K103790 TriMark, K041759 Connect, GUDID Infinity) are not registered as their own source text and were not used.',
  platforms=[])]
json.dump(dict(connections=conns,systems=systems,instruments=[]),open('data/entries/89-ace.json','w'),indent=1,ensure_ascii=False)
print('ok')
