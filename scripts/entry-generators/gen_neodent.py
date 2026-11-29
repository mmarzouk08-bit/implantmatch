# Neodent entries, Stage 2 group 2. Primary: Neodent Catalog (US) USLIT.2040, 4/2026 (src-g2-ne-01); cross-check:
# GM Brochure USLIT.2004 (src-g2-ne-02). Lines: Grand Morse (GM), Helix GM Narrow (NGM), Zi Ceramic.
# Helix Short (HS) also has digital parts (108.226 / 101.108) but is not entered in this pass.
# The GM Titanium Base page (p.23) and Titanium Base C page (p.26) were read on the rendered pages.
import json,re
SRC={x['id']:x for x in json.load(open('data/entries/sources.json'))}
_pc={}
def pages(src):
    if src not in _pc:
        out={}
        for f in (SRC[src]['textFile'],SRC[src]['textFile'].replace('.txt','.raw.txt')):
            t=open(f).read(); p=re.split(r'=====\[PAGE (\d+)\]=====',t)
            for i in range(1,len(p),2): out[int(p[i])]=out.get(int(p[i]),'')+' ¦ '+re.sub(r'\s+',' ',p[i+1].replace('\xad',''))
        _pc[src]=out
    return _pc[src]
def find(src,s,near=None):
    hits=[pg for pg,tx in sorted(pages(src).items()) if s in tx]
    if not hits: raise SystemExit(f'"{s}" not found in {src}')
    if near is not None:
        if near not in hits: raise SystemExit(f'"{s}" not on p.{near} of {src} (found on {hits})')
        return near
    return hits[0]
def C(src,q,page=None,**kw): return dict(src=src,page=find(src,q,page),quote=q,**kw)
N='src-g2-ne-01'; NB='src-g2-ne-02'; M='Neodent'
conns=[
 dict(id='conn-ne-gm',name='Neodent Grand Morse (16° Morse taper with internal indexation)',type='conical-hex',
   claim=C(N,'a deep 16° Morse Taper including an internal indexation',4,extraSrc=[C(NB,'16° Morse Taper Connection',2),C('src-g2-ne-05','with internal hex indexing feature',9)],
     note='The FDA 510(k) K180536 (regulator copy) describes the indexation as an internal hex. One prosthetic platform for all GM implant diameters. GM Narrow is a separate, narrower connection.')),
 dict(id='conn-ne-gmn',name='Neodent GM Narrow (16° Morse taper with internal hex indexation)',type='conical-hex',
   claim=C(N,'16° Morse Taper connection',110,extraSrc=[C(N,'The connection is designed with internal hexagonal indexation',110)],
     note='Only on the Ø2.9 Helix GM Narrow implant. Same 16° concept as Grand Morse but its own scanbody, analog and titanium base (NGM codes); GM parts are not listed for it.')),
 dict(id='conn-ne-zi',name='Neodent ZiLock (ceramic straight internal connection, 6 lobes)',type='other',
   claim=C(N,'ZiLock™ is a ceramic straight internal connection with',149,extraSrc=[C(N,'6 lobes and 6 points.',149)],
     note='Zirconia (ceramic) two-piece implant. Not conical and not a hex, so typed "other".')),
]
systems=[
 dict(id='sys-ne-gm',manufacturer=M,line='Grand Morse (GM)',productStatus='current',level='bone-level',connectionId='conn-ne-gm',
   claims=[C(N,'All Neodent Grand Morse implants feature the Grand Morse connection regardless',5,note='Current US catalog USLIT.2040 (4/2026), "One prosthetic platform".',extraSrc=[C(NB,'connection regardless of the implant diameter.',5)])],
   notes='One prosthetic platform for all GM implant diameters. The Hybrid Repositionable (printed-model) analog still comes in three body sizes, chosen by implant diameter: Ø3.5/3.75, Ø4.0/4.3, Ø5.0/6.0.',
   platforms=[dict(id='ne-gm',label='Single GM platform (all Grand Morse diameters)',
     claim=C(N,'All Neodent Grand Morse implants feature the Grand Morse connection regardless',5,note='Catalog text "ONE PROSTHETIC PLATFORM", not a diameter table, so no implant diameters are listed here.'),implantDiameters=[])]),
 dict(id='sys-ne-gmn',manufacturer=M,line='Helix GM Narrow (Ø2.9)',productStatus='current',level='bone-level',connectionId='conn-ne-gmn',
   claims=[C(N,'The Ø2.9 mm Helix features the strong and stable GM Narrow connection',110,note='Current US catalog USLIT.2040 (4/2026).')],
   notes='Ø2.9 mm implant only. Its parts carry the NGM prefix and are not interchangeable with Grand Morse parts.',
   platforms=[dict(id='ne-gmn',label='GM Narrow (Helix GM Narrow Ø2.9)',claim=C(N,'The Ø2.9 mm Helix features the strong and stable GM Narrow connection',110),implantDiameters=[])]),
 dict(id='sys-ne-zi',manufacturer=M,line='Zi Ceramic (zirconia, two-piece)',productStatus='current',level='bone-level',connectionId='conn-ne-zi',
   claims=[C(N,'ZiLock™ connection',152,note='Current US catalog USLIT.2040 (4/2026). Implants Ø3.75 and Ø4.3.')],
   notes='Ceramic implant with ZiLock connection, Ø3.75 and Ø4.3. One scanbody and one analog code are listed for both diameters.',
   platforms=[dict(id='ne-zi',label='ZiLock (Zi Ø3.75 / Ø4.3)',claim=C(N,'Ø3.75 mm Ø4.3 mm',149,ready=False,
       note='The catalog lists Zi implants Ø3.75 and Ø4.3 and a single Zi scanbody (108.222) and analog (101.080), but does not say in words that both diameters share one prosthetic platform.'),implantDiameters=[])]),
]
CN={'sys-ne-gm':'conn-ne-gm','sys-ne-gmn':'conn-ne-gmn','sys-ne-zi':'conn-ne-zi'}
GM=('sys-ne-gm','ne-gm'); GN=('sys-ne-gmn','ne-gmn'); ZI=('sys-ne-zi','ne-zi')
instruments=[]
def F(sp,q,pg,**kw): return dict(sys=sp[0],plat=sp[1],section=None,**C(N,q,pg,**kw))
def I(iid,kind,name,arts,fits,note=None):
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,fitsConnectionIds=sorted({CN[f['sys']] for f in fits}),fits=fits,note=note))
HY=[C(N,'Neodent® Hybrid Repositionable Analogs can be used in prototyped',104)]
I('inst-ne-gm-scanbody','scan-body','GM Exact Implant Intraoral Scanbody (intraoral and model)',['108.207'],
  [F(GM,'108.207 GM Exact Implant Intraoral Scanbody (intraoral and model)',104,extraSrc=[C(N,'GM Exact Titanium Base with Removable Screw 4mm',23)])])
for a,d in [('101.103','3.5/3.75'),('101.089','4.0/4.3'),('101.090','5.0/6.0')]:
    I(f'inst-ne-gm-hybridanalog-{a[-3:]}','analog',f'GM Hybrid Repositionable Analog {d} (printed or plaster model)',[a],
      [F(GM,f'{a} GM Hybrid Repositionable Analog {d}',104,extraSrc=HY,note=f'Single GM platform; this analog body is for implants Ø{d.replace("/"," / Ø")}.')])
GTB=[f'135.{n}' for n in list(range(355,360))+list(range(367,372))+list(range(379,384))+list(range(391,395))+list(range(361,366))+list(range(373,378))+list(range(385,390))+list(range(395,399))]
I('inst-ne-gm-tibase-exact','ti-base','GM Exact Titanium Base with Removable Screw (4 mm / 6 mm post; Ø3.5/4.5/5.5/6.5)',GTB,
  [F(GM,'GM Exact Titanium Base with Removable Screw 4mm',23,note='Rendered page: engaging ("Exact") single-unit titanium base; scan with 108.207 and print the model with the GM Hybrid Repositionable analog. 20 Ncm.')])
I('inst-ne-gm-tibase-bridge','ti-base','GM Titanium Base for Bridge (multiple-unit, Ø3.5/4.5/5.5)',[f'135.{n}' for n in range(399,414)],
  [F(GM,'GM Titanium Base for Bridge',24,note='Multiple-unit screw-retained base; 20 Ncm.')])
I('inst-ne-gm-tibase-as','ti-base','GM Titanium Base Angled Solution (AS), up to 15° (Ø4.0/4.5/5.5)',[f'135.{n}' for n in range(327,345)],
  [F(GM,'GM Titanium Base Angled Solution (AS)',25,note='Tighten with the Angled Solution Screwdriver (105.150-105.152 torque wrench, 105.147-105.149 contra-angle), not the Neo Screwdriver.')])
I('inst-ne-gm-tibase-c','ti-base','Titanium Base C for GM Exact (CEREC, Ø4.65)',[f'135.{n}' for n in range(349,355)],
  [F(GM,'Titanium Base C for GM Exact',26,extraSrc=[C(N,'inCoris ZI Neodent® GM, CM, HE, IIPluss',26)],note='For Sirona CEREC / inLab: select the comparable third-party Ti-base in the software (rendered page). The CEREC scanbody is bought from Dentsply Sirona, or use the GM Scanbase for C.')])
I('inst-ne-gm-scanbase-c','scan-body','GM Scanbase for C (CEREC workflow, GH 0.8-5.5)',[f'108.{n}' for n in range(228,234)],
  [F(GM,'GM Scanbase for C',26,note='Alternative to the Titanium Base C for scanning; use the same gingival height as the Titanium Base C. A CEREC scanbody goes on top.')])
I('inst-ne-gmn-scanbody','scan-body','NGM Implant Scanbody (intraoral and model)',['108.221'],
  [F(GN,'108.221 NGM Implant Scanbody (intraoral and model)',104,extraSrc=[C(N,'NGM Exact Titanium Base for Crown Ø3.5',121)])])
I('inst-ne-gmn-hybridanalog','analog','NGM Hybrid Analog (printed or plaster model)',['101.107'],
  [F(GN,'101.107 NGM Hybrid Analog',104,extraSrc=HY)])
I('inst-ne-gmn-tibase','ti-base','NGM Exact Titanium Base for Crown Ø3.5 (4 mm / 6 mm post)',[f'135.{n}' for n in range(414,424)],
  [F(GN,'NGM Exact Titanium Base for Crown Ø3.5',121,note='Engaging single-unit base; 20 Ncm.')])
I('inst-ne-zi-scanbody','scan-body','Zi Implant Scanbody (intraoral and model)',['108.222'],
  [F(ZI,'108.222 Zi Implant Scanbody (intraoral and model)',104,extraSrc=[C(N,'Zi Base Neo screwdriver connection;',157)])])
I('inst-ne-zi-hybridanalog','analog','Hybrid Repositionable Analog Zi Implant (printed or plaster model)',['101.080'],
  [F(ZI,'101.080 Hybrid Repositionable Analog Zi Implant',104,extraSrc=HY)])
I('inst-ne-zi-base','ti-base','Zi Base (zirconia base for crowns, Ø3.75 / Ø4.5; not titanium)',['135.254','135.255','135.440','135.441','135.256','135.257','135.442','135.443'],
  [F(ZI,'Zi Base Neo screwdriver connection;',157,note='Ceramic (zirconia) base, the Zi line\'s equivalent of a titanium base; scan with 108.222. 32 Ncm per the page.')])
NEO=['105.133','105.132','105.157','104.058','104.060','104.070','105.146','105.135','105.160','105.167']
I('inst-ne-neoscrewdriver','driver','Neo Screwdriver (manual; Torque Connection for torque wrench / contra-angle)',NEO,
  [F(GM,'Neo Screwdriver Torque Connection - Torque Wrench',46,extraSrc=[C(N,'The Neo Screwdriver has a star',5)],note='GM catalog: the Neo Screwdriver (star tip) fits all GM healing abutments, cover screws and "most of the restorative screws". The GM Titanium Base AS needs the Angled Solution Screwdriver instead.'),
   F(GN,'Neo Screwdriver Torque Connection - Torque Wrench',46,extraSrc=[C(N,'One Screwdriver available both for Neodent® GM and GM Narrow',111)]),
   F(ZI,'Neo Screwdriver Torque Connection - Torque Wrench',46,extraSrc=[C(N,'Zi Base Neo screwdriver connection;',157)],note='Zi pages state "Neo screwdriver connection" for the Zi Base and other Zi abutments.')],
  note='Manual 104.058/104.060/104.070; Torque Connection for torque wrench 105.133/105.132/105.157; for contra-angle 105.146/105.135/105.160/105.167.')
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/81-neodent.json','w'),indent=1,ensure_ascii=False)
print(len(systems),sum(len(s['platforms']) for s in systems),len(instruments))
