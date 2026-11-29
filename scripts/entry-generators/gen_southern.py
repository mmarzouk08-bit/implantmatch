# Southern Implants entries, Stage 2 group 2: External Hex, Deep Conical, M-Series Internal Hex, Provata (Internal Hex), SP1.
# Primary for digital parts: CAT-2063 SIDIGITAL (2026) workflow tables, one page per prosthetic interface. Each row of a table
# gives scan flag, digital lab analogue, compatible implants, and the abutments (SI-BASE, TIB/TIBS, ...). The system catalogs
# (CAT-2020, 2042, 2043, 2093) give the interface names, the connection, the screws and the drivers.
# Not entered: Internal Octagon (IT), Tri-Nex and Compact Conical (MC) pages of CAT-2063 (no system catalog in the source set;
# MC is an abutment-level interface).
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
            for i in range(1,len(p),2): out[int(p[i])]=out.get(int(p[i]),'')+' ¦ '+re.sub(r'\s+',' ',p[i+1].replace('­',''))
        _pc[src]=out
    return _pc[src]
def find(src,s,page=None):
    for pg,tx in sorted(pages(src).items()):
        if (page is None or pg==page) and s in tx: return pg
    raise SystemExit(f'"{s}" not found in {src}'+(f' p.{page}' if page else ''))
def grab(src,page,pat):
    m=re.search(pat,pages(src)[page])
    if not m: raise SystemExit(f'/{pat}/ not found in {src} p.{page}')
    return m.group(0)
def C(src,q,page=None,**kw): return dict(src=src,page=find(src,q,page),quote=q,**kw)
def codes(src,page,pat): return sorted(set(re.findall(pat,pages(src)[page])))
D,EX,DC,IH,SP='src-g2-si-2063','src-g2-si-2020','src-g2-si-2042','src-g2-si-2043','src-g2-si-2093'
M='Southern Implants'
conns=[
 dict(id='conn-si-ex',name='Southern Implants External Hex',type='external-hex',
   claim=C(EX,'EXTERNAL HEX CONNECTION Most established and trusted connection with proven clinical success.',
     note='CAT-2020 back page. Five prosthetic interfaces (IP Ø3.0, IBN Ø3.25, IB Ø4.0, BA Ø5.0, BBB Ø6.0); each has its own scan flag, analogue and abutments.')),
 dict(id='conn-si-dc',name='Southern Implants Deep Conical (conical with double hex)',type='conical-hex',
   claim=C(DC,'Double Hex Indexing Providing 12 different prosthetic seating.',extraSrc=[C(DC,'DEEP CONICAL IMPLANT FEATURES')],
     note='CAT-2042 "Deep Conical Implant features": deep conical connection with double-hex indexing (12 positions).')),
 dict(id='conn-si-ih',name='Southern Implants Internal Hex (M-Series and Provata)',type='internal-hex',
   claim=C(D,'compatible with the Deep Conical and Internal Hex (M-Series and PROVATA) implant ranges.',
     extraSrc=[C(IH,'Standard internal cone interfacing prosthetics')],
     note='CAT-2063 names the M-Series and Provata ranges as "Internal Hex". Provata Standard and M-Series Standard use the same scan flag, analogue and TIB (CAT-2063 p.28 and p.31); Provata Narrow (3M) and Wide (Z) are other sizes.')),
 dict(id='conn-si-sp',name='Southern Implants Single Platform (SP1), indexing hex',type='internal-hex',
   claim=C(SP,'The dimples are aligned with the corners of the indexing hex to assist with accurate engaging abutment alignment.',ready=False,
     extraSrc=[C(SP,"a unified prosthetic platform across all diameters")],
     note='CAT-2093 says the implant has an "indexing hex" (hex width 2.0 mm across flats, implant table p.18) and one prosthetic platform for all diameters, but it does not name the connection type in words (e.g. whether the seat is conical). Type internal-hex is inferred; Max to confirm.')),
]
# ---- platforms: (system, plat id, label, SIDIGITAL page, system-catalog claim)
EXP=[('ip','30','Ø3.0 mm IP Interface',19,7),('ibn','34','Ø3.25 mm IBN Interface',20,11),('ib','40','Ø4.0 mm IB Interface',21,15),
     ('ba','50','Ø5.0 mm BA Interface',22,19),('bbb','60','Ø6.0 mm BBB Interface',23,23)]
DCP=[('dc3','Ø3.0 mm DC3 Interface',24,'Prosthetic Flowchart Ø3.0 mm DC3 Interface'),('dc4','Ø4.0 mm DC4 Interface',25,'Prosthetic Flowchart Ø4.0 mm DC4 Interface'),
     ('dc5','Ø5.0 mm DC5 Interface',26,'Ø5.0 mm DC5 Interface'),('dcr5','Ø5.0 mm Platform Matched Interface (DCR5)',27,'Prosthetic Flowchart Platform Matched Interface - For Single Unit Posterior Restorations')]
PL={}  # plat id -> (sys id, SIDIGITAL page)
def P(sid,pid,label,claim): return dict(id=pid,label=label,claim=claim,implantDiameters=[])
ex_plats=[]
for k,n,lab,dp,cp in EXP:
    pid=f'si-ex-{k}'; PL[pid]=('sys-si-ex',dp)
    ex_plats.append(P('sys-si-ex',pid,f'{lab} (External Hex)',C(EX,f'Prosthetic Flowchart {lab}',cp,
        extraSrc=[C(D,grab(D,dp,r'External Hex Ø[0-9.]+ mm Platform interface'),dp)],
        note=f'CAT-2063 p.{dp} lists the compatible implant codes for this interface. Pick the interface from the implant record: Co-Axis and reduced-platform implants are platform-shifted (CAT-2020 p.72: Ø4.0 mm implants with Ø3.25 mm prosthetics, Ø5.0 mm implants with Ø4.0 mm prosthetics).')))
dc_plats=[]
DCNOTE={'dc3':'CAT-2042 implant table (p.39): connection diameter 2.30 for Ø3.0 implants (DCT30/DCC30) and for the Ø3.5 12° Co-Axis implants (DCT35-12D/DCC35-12D), whose flowchart is the DC3 interface.',
        'dc4':'CAT-2042 implant table (p.39): connection diameter 2.80 for Ø3.5 and Ø4.0 implants, Ø4.0 and Ø5.0 12° Co-Axis, and the Ø5.0 reduced platform DCR50.',
        'dc5':'CAT-2042 implant table (p.39): connection diameter 3.83 for Ø5.0 implants (DCT50/DCC50).',
        'dcr5':'Only for the Ø5.0 mm reduced-platform implants (CAT-2063 p.27 lists "Platform matched: DCR50xx"). Uses the DC4 scan flag (SFT-DC4) but its own analogue LAD-DCR5.'}
for k,lab,dp,q in DCP:
    pid=f'si-{k}'; PL[pid]=('sys-si-dc',dp)
    dc_plats.append(P('sys-si-dc',pid,f'{lab} (Deep Conical)',C(DC,q,extraSrc=[C(D,grab(D,dp,r'Deep Conical \(DC\) Ø[^|¦]*?Platform interface'),dp)],note=DCNOTE[k])))
def diam(src,code,mm):
    q=grab(src,find(src,code+' '),re.escape(code)+r' Ø[0-9.]+ mm [0-9.]+ [0-9.]+ [0-9./ ]+?(?:Standard|Platform matched)')
    return dict(mm=mm,src=src,page=find(src,q),quote=q)
m_plats=[P('sys-si-m','si-m-std','Standard Interface, M (M-Series Internal Hex)',C(IH,'Prosthetic Flowchart Standard Interface',7,
            extraSrc=[C(D,'M-Series (Internal Hex) M Platform interface',28)],
            note='CAT-2043 implant table: Ø3.75 (IM-T37), Ø4.2 (IM-T42, IM-T42-12D) and Ø5.0 (IM-T50) all take the Standard interface; IM-T50 also takes the Platform Matched one.')),
         P('sys-si-m','si-m-p45','Platform Matched Interface, M-P45 (M-Series Ø5.0 only)',C(IH,'Platform Matched Interface',15,
            extraSrc=[C(IH,'Warning: these Platform Matched Prosthetics are not compatible with Ø3.7 mm/ Ø4.2 mm Internal Hex implants')],
            note='For Ø5.0 mm (IM-T50) implants only (CAT-2063 p.29 lists "Platform matched: IM-T50xx").'))]
m_plats[0]['implantDiameters']=[diam(IH,'IM-T37','3.75'),diam(IH,'IM-T42','4.2'),diam(IH,'IM-T50','5.0')]
m_plats[1]['implantDiameters']=[diam(IH,'IM-T50','5.0')]
PL.update({'si-m-std':('sys-si-m',28),'si-m-p45':('sys-si-m',29)})
PROP=[('n','Narrow Platform interface (3M)',30,'Provata (Internal Hex) Narrow Platform interface','CAT-2063 lists MSC-PRO3xx and MSC-PRO12D3xx implants.'),
      ('std','Standard Platform interface (M)',31,'Provata (Internal Hex) Standard Platform interface','CAT-2063 lists MSC-PRO4xx, MSC-PRO5xx, their 12° versions and MSC-PROMAX6xx. Same scan flag, analogue and TIB as the M-Series Standard interface.'),
      ('pm','Platform matched interface (M-P45)',32,'Platform matched interface','CAT-2063 lists MSC-PRO5xx and MSC-PRO12D5xx implants. Same scan flag, analogue and TIB as the M-Series Platform Matched interface.'),
      ('w','Wide Platform interface (Z)',33,'Provata (Internal Hex) Wide Platform interface','CAT-2063 lists MSC-PRO6xx and PROMAX7/8/9 implants.')]
pro_plats=[]
for k,lab,dp,q,nt in PROP:
    pid=f'si-pro-{k}'; PL[pid]=('sys-si-pro',dp)
    pro_plats.append(P('sys-si-pro',pid,f'{lab} (Provata)',C(D,q,dp,note=nt+' No Provata system catalog is in the source set; CAT-2063 is the only source.')))
sp_plats=[P('sys-si-sp','si-sp-std','Standard (SP) Interface (SP1)',C(SP,'Prosthetic Flowchart Standard (SP) Interface',extraSrc=[C(D,'Single Platform (SP1) Standard Platform interface',34)],
            note='One prosthetic platform for every SP1 diameter (Ø3.5, 3.75, 4.0, 4.5, 5.0, 6.0 and the Ø4.0 pterygoid PT-SP40), per CAT-2093 p.9 and the CAT-2063 p.34 implant list.')),
          P('sys-si-sp','si-sp-pm','Platform Matched (SP-PM) Interface (SP1 Ø4.5/5.0/6.0 only)',C(SP,'Platform Matched (SP-PM) Interface',8,
            extraSrc=[C(SP,'Warning: these platform matched prosthetics are not compatiable with SP1 Ø3.5 or Ø4 mm implants.')],
            note='For SP1 Ø4.5, Ø5.0 and Ø6.0 implants only (CAT-2093 p.7; CAT-2063 p.35 lists MSC-SP45xx, MSC-SP50xx, MSC-SP60xx).'))]
PL.update({'si-sp-std':('sys-si-sp',34),'si-sp-pm':('sys-si-sp',35)})
systems=[
 dict(id='sys-si-ex',manufacturer=M,line='External Hex (incl. Piccolo, Co-Axis, MAX)',productStatus='current',level='bone-level',connectionId='conn-si-ex',
   claims=[C(EX,'Prosthetic Flowchart Ø3.0 mm IP Interface',note='CAT-2020 External Hex catalogue (PDF dated 2025-03-18). No sentence in CAT-2020 or CAT-2063 says the Southern External Hex is Brånemark/Nobel compatible, so no cross-brand note is entered.')],
   notes='Five external-hex interfaces: IP Ø3.0, IBN Ø3.25, IB Ø4.0, BA Ø5.0, BBB Ø6.0. Co-Axis (angled) and reduced-platform implants use a smaller interface than their body diameter; read the interface on the implant label. MAX Ø9.0 has its own interface (MAX-9) and is not entered.',
   platforms=ex_plats),
 dict(id='sys-si-dc',manufacturer=M,line='Deep Conical (DC)',productStatus='current',level='bone-level',connectionId='conn-si-dc',
   claims=[C(DC,'Prosthetic Flowchart Ø3.0 mm DC3 Interface',note='CAT-2042 Deep Conical catalogue (PDF dated 2025-02-06).')],
   notes='Interfaces DC3, DC4, DC5 and the platform-matched DCR5 for the Ø5.0 reduced-platform implant. The interface does not follow body diameter (e.g. Ø3.5 Co-Axis is DC3, Ø5.0 Co-Axis is DC4).',
   platforms=dc_plats),
 dict(id='sys-si-m',manufacturer=M,line='M-Series Internal Hex (IM-T37/42/50, Co-Axis IM-T42-12D)',productStatus='current',level='bone-level',connectionId='conn-si-ih',
   claims=[C(IH,'Ø3.75 mm / Ø4.2 mm / Ø5.0 mm Implants (Tapered)',note='CAT-2043 Internal Hex catalogue (PDF dated 2024-06-14). It covers the M-Series implants; Provata is entered separately from CAT-2063.')],
   notes='Standard interface for all M-Series implants; Ø5.0 implants can also take the Platform Matched (M-P45) interface for single posterior teeth.',
   platforms=m_plats),
 dict(id='sys-si-pro',manufacturer=M,line='Provata (Internal Hex)',productStatus='current',level='bone-level',connectionId='conn-si-ih',
   claims=[C(D,'Provata (Internal Hex) Narrow Platform interface',30,note='Entered from CAT-2063 SIDIGITAL (2026) only; no Provata system catalog is in the source set.')],
   notes='Four interfaces: Narrow (3M), Standard (M, shared with M-Series), Platform matched (M-P45, shared with M-Series) and Wide (Z).',
   platforms=pro_plats),
 dict(id='sys-si-sp',manufacturer=M,line='Single Platform (SP1)',productStatus='current',level='bone-level',connectionId='conn-si-sp',
   claims=[C(SP,"a unified prosthetic platform across all diameters",note='CAT-2093 SP1 catalogue (PDF dated 2026-02-11).')],
   notes='One Standard (SP) interface for all diameters; Ø4.5, Ø5.0 and Ø6.0 implants can also take the Platform Matched (SP-PM) interface.',
   platforms=sp_plats),
]
# ---- instruments
instruments=[]; IDX={}
CONN={'sys-si-ex':'conn-si-ex','sys-si-dc':'conn-si-dc','sys-si-m':'conn-si-ih','sys-si-pro':'conn-si-ih','sys-si-sp':'conn-si-sp'}
def add(iid,kind,name,arts,fit,note=None):
    if iid not in IDX:
        IDX[iid]=dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,fitsConnectionIds=[],fits=[],note=note); instruments.append(IDX[iid])
    i=IDX[iid]; assert i['articleNumbers']==arts,(iid,arts)
    i['fits'].append(fit); c=CONN[fit['sys']]
    if c not in i['fitsConnectionIds']: i['fitsConnectionIds'].append(c)
SYSCAT={'sys-si-ex':EX,'sys-si-dc':DC,'sys-si-m':IH,'sys-si-sp':SP}
def sysextra(sid,code,kind,lad):
    # system-catalog flowchart page that lists both this platform's scan flag and analogue
    src=SYSCAT.get(sid)
    if not src: return []
    tag='scanning (?:flag|ﬂag)' if kind=='sf' else 'digital analogue|analogue and digital'
    for pg,tx in sorted(pages(src).items()):
        if not (re.search(re.escape(code)+r'(?![-A-Z0-9])',tx) and re.search(re.escape(lad)+r'(?![-A-Z0-9])',tx)): continue
        m=re.search(re.escape(code)+r'(?: LAD-[A-Z0-9-]+)? \((?:'+tag+r')\)',tx)
        return [dict(src=src,page=pg,quote=m.group(0) if m else code)]
    return []
for pid,(sid,dp) in PL.items():
    line=grab(D,dp,r'SFT-[A-Z0-9-]+ LAD-[A-Z0-9-]+')
    sft,lad=line.split()[:2]
    add(f'inst-{sft.lower()}','scan-body',f'Scan flag {sft} (SIDigital libraries)',[sft],
        dict(sys=sid,plat=pid,**C(D,line,dp),extraSrc=sysextra(sid,sft,'sf',lad),note='Workflow table, "Scan flag" and "Digital lab analogue" columns; row read on the rendered page.'),
        note='Scan flag for the SIDigital (3Shape, exocad, Dental Wings) libraries. For the Sirona TIB workflow a Sirona scan body (size L or S) is placed on the TIB instead (CAT-2063 p.17).')
    add(f'inst-{lad.lower()}','analog',f'Digital lab analogue {lad} (printed model)',[lad],
        dict(sys=sid,plat=pid,**C(D,line,dp),extraSrc=sysextra(sid,lad,'an',lad),note='Workflow table, "Digital lab analogue" column; row read on the rendered page.'),
        note='Digital analogue, supplied with laboratory analogue screw LAD-S (CAT-2020/2043 torque tables).')
    # TIB (Sirona) / TIBS (narrow)
    for pref,nm in [('TIB','Ti-Base (TIB), Sirona-compatible'),('TIBS','Narrow Ti-Base (TIBS), Sirona-compatible')]:
        q=re.search(r'SI \S+ '+('Narrow ' if pref=='TIBS' else '')+r'Ti-Base \('+pref+r'\) [“"][^”"]+[”"]',pages(D)[dp])
        if not q: continue
        arts=[c for c in codes(D,dp,r'\b'+pref+r'-[A-Z0-9.-]*[A-Z0-9]') ]
        if pref=='TIB': arts=[c for c in arts if not c.startswith('TIBS')]
        key=f'inst-si-{pref.lower()}-'+lad.lower().replace('lad-','')
        sw=re.search(r'(?:BO|FX|NB RS) [0-9.]+ ?[LS]',pages(D)[dp])
        add(key,'ti-base',f'{nm} {", ".join(arts)}',arts,
            dict(sys=sid,plat=pid,**C(D,q.group(0),dp),note='Workflow table, TIB row; row read on the rendered page.'+(f' Sirona software selection "{sw.group(0)}" is a CEREC library choice, not a statement that other brands\' parts fit.' if sw else '')),
            note='Titanium base for CEREC/Sirona workflows; collars 0.6 (no suffix), 1.5 and 3 mm. N in the code = non-engaging. Do not reduce the diameter or shorten it when used with Sirona (CAT-2063 p.15).')
    q=re.search(r'SI \S+ Si-Base \(SIB\) [“"][^”"]+[”"]',pages(D)[dp])
    arts=codes(D,dp,r'\bSIB-[A-Z0-9.-]*[0-9]')
    if pid=='si-pro-w':
        fit=dict(sys=sid,plat=pid,**C(D,q.group(0),dp),ready=False,
                 note='On the Provata Wide page the SI-BASE row names the M-P45 library ("SI M-P45 Si-Base (SIB)", scan flag "SFT-M") and SIB-M-PM codes, while the page scan flag and analogue are SFT-Z / LAD-Z. Row read on the rendered page; this looks like a table error. Not ready until Southern confirms.')
    else:
        fit=dict(sys=sid,plat=pid,**C(D,q.group(0),dp),note='Workflow table, SI-BASE row; (H4.5)/(H6)/(H8) after each code in the table are chimney heights in the design library. Row read on the rendered page.'+(' The library name in this row reads "SP-PM" on the Standard page; the codes are the standard SIB-SP/SIB-NSP ones.' if pid=='si-sp-std' else ''))
    key='inst-si-sib-'+('m-p45' if pid=='si-pro-w' else lad.lower().replace('lad-',''))
    add(key,'ti-base',f'SI-BASE abutment {arts[0].rsplit("-",1)[0]} (engaging and non-engaging)',arts,fit,
        note='SI-BASE: titanium base with 8 mm chimney (laser-marked at 4.5 and 6 mm), yellow anodised, collars 1.5/3/5 mm, Narrow or Wide abutment platform. N in the code = non-engaging.')
add('inst-si-tibs-sp','ti-base','Narrow Ti-Base (TIBS) TIBS-SP, TIBS-SP-C1.5, TIBS-SP-C3 (SP1)',['TIBS-SP','TIBS-SP-C1.5','TIBS-SP-C3'],
    dict(sys='sys-si-sp',plat='si-sp-std',**C(SP,'TIBS-SP TIBS-SP-C1.5 TIBS-SP-C3',5),
         note='CAT-2093 Standard (SP) flowchart, prosthetic components column: engaging, collars 0.75/1.5/3 mm, packaged with titanium screw; read on the rendered page. CAT-2063 (SP1 Standard page) does not list a TIBS for SP1, only TIB-SP/TIB-NSP.'),
    note='Narrow titanium base for SP1 (engaging only).')
# drivers
D122=['I-HD-S/M/L','I-HHD-22S/M/L','I-WI-22S/M/L']
for pid,(sid,dp) in PL.items():
    if sid in ('sys-si-ex','sys-si-dc','sys-si-sp'):
        ex=[C(DC,'1.22 Hex Prosthetic screws')] if sid=='sys-si-dc' else [C(SP,'Hex (1.22 mm)')] if sid=='sys-si-sp' else [C(EX,'Piccolo screws (M1.6) 1.22 Hex')] if pid=='si-ex-ip' else [C(EX,'2 Series screws (M2) 1.22 Hex')]
        add('inst-si-drv-122','driver','1.22 mm hex driver: handheld I-HD-S/M/L, handpiece I-HHD-22S/M/L, wrench insert I-WI-22S/M/L',D122,
            dict(sys=sid,plat=pid,**C(D,'I-HD-S/M/L I-HHD-22S/M/L I-WI-22S/M/L',44),extraSrc=ex,
                 note='CAT-2063 drivers page: the 1.22 mm hex drivers are tagged External Hex, Deep Conical, SP1 (and Angled Compact Conical); tags read on the rendered page.'+(' External Hex retaining screws also come in slotted and Unigrip heads (TSSZ/TSUZ); this driver is for the hex-head screws (TSHZ, TS-P-16).' if sid=='sys-si-ex' else '')))
U=['I-HD-22U-S/M/L','I-HHD-22U-S/M/L','I-WI-22U-S/M/L']
for pid,(sid,dp) in PL.items():
    if sid=='sys-si-dc': f=dict(**C(DC,'universal drivers are compatible with both 1.22 and 1.27 hex screws:'),extraSrc=[C(DC,'1.22 Hex Prosthetic screws')])
    elif sid in ('sys-si-m','sys-si-pro'):
        f=dict(**C(IH,'Universal 1.22/1.27'),extraSrc=[C(IH,'universal drivers are compatible with both 1.22 and 1.27 hex screws:'),C(IH,'1.27 Hex Prosthetic screws M1.8 TS-Z-18')])
        if sid=='sys-si-pro': f.update(ready=False,note='From the M-Series catalog (CAT-2043): the universal driver fits 1.27 hex screws such as TS-Z-18. CAT-2063 lists TS-Z-18 (Standard, Platform matched, Wide) and TS-Z-16 (Narrow) as the Provata retaining screws and tags this driver "Internal Hex" (p.44), but no Provata catalog confirms the screw head.')
    elif sid=='sys-si-ex': f=dict(**C(EX,'I-HD-22U-S/M/L'),extraSrc=[C(EX,'universal drivers are compatible with both 1.22 and 1.27 Hex screws:')],note='CAT-2020 prosthetic tray lists the universal 1.22/1.27 hex drivers; for the hex-head retaining screws.')
    else: f=dict(**C(D,'I-HD-22U/M/L I-HHD-22US/M/L I-WI-22US/M/L',44),checkArticles=False,
                 note='CAT-2063 p.44 tags the universal 1.22/1.27 drivers for Internal Hex, External Hex, Deep Conical and SP1 (read on the rendered page) but spells the codes "I-HD-22U/M/L, I-HHD-22US/M/L, I-WI-22US/M/L"; the codes used here are the system catalogs\' spelling. CAT-2093 lists only the 1.22 drivers.',ready=False)
    add('inst-si-drv-univ','driver','Universal 1.22/1.27 mm hex driver: handheld I-HD-22U-S/M/L, handpiece I-HHD-22U-S/M/L, wrench insert I-WI-22U-S/M/L',U,dict(sys=sid,plat=pid,**f))
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/87-southern.json','w'),indent=1,ensure_ascii=False)
print(len(systems),sum(len(s['platforms']) for s in systems),len(instruments))
for i in instruments: print(i['id'],i['articleNumbers'][:4],len(i['articleNumbers']),[f['plat'] for f in i['fits']])
