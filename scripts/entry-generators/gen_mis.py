# MIS entries, Stage 2 group 2. Primary: the US Conical Connection catalog (Rev.11, src-g2-mis-01) for C1, V3, MIS LYNX
# and the US Internal Hexagon catalog (Rev.20, src-g2-mis-02) for SEVEN and M4. Cross-checks: the international
# editions (mis-03, mis-04) and the Prosthetic Options brochures (mis-05, mis-06). Ti-base pages 85-86 (conical) and
# 88 (internal hex) were read on the rendered page: the V3 narrow platform has its own parts (VN-, color code "VN").
# Lance+ is not in any registered MIS catalog (only the FDA letter), so it is not entered.
import json,re
SRC={x['id']:x for x in json.load(open('data/entries/sources.json'))}
_WS=re.compile('[\t\n\v\f\r    -     　﻿]+')
def norm(s): return _WS.sub(' ',s.replace('­','')).strip()   # same as build-data's norm()
_pc={}
def pages(src):
    if src not in _pc:
        out={}
        for f in (SRC[src]['textFile'],SRC[src]['textFile'].replace('.txt','.raw.txt')):
            try: t=open(f).read()
            except FileNotFoundError: continue
            p=re.split(r'=====\[PAGE (\d+)\]=====',t)
            for i in range(1,len(p),2): k=int(p[i]); out[k]=(out[k]+' ¦ ' if k in out else '')+norm(p[i+1])
        _pc[src]=out
    return _pc[src]
def find(src,s):
    n=norm(s); assert len(n.split(' '))<25,f'quote too long: {s}'
    for pg,tx in sorted(pages(src).items()):
        if n in tx: return pg
    raise SystemExit(f'"{s}" not found in {src}')
def C(src,q,**kw):
    d=dict(src=src,page=find(src,q),quote=q,**kw)
    if d.get('section'): assert norm(d['section']) in pages(src)[d['page']],d['section']
    return d
K,H,KI,HI,KO,HO,FDA='src-g2-mis-01','src-g2-mis-02','src-g2-mis-03','src-g2-mis-04','src-g2-mis-05','src-g2-mis-06','src-g2-mis-08'
M='MIS (Dentsply Sirona)'
conns=[
 dict(id='conn-mis-conical',name='MIS Conical Connection (C1, V3, MIS LYNX)',type='conical',
   claim=C(K,'MIS LYNX Conical Connection Ø3.30 NP',extraSrc=[C(FDA,'Conical, Cone angulation 12°')],
     note='The US catalog names the connection "Conical Connection" on every implant page. The FDA 510(k) K251647 comparison table gives a 12° cone. Anti-rotation (indexed) and free-rotation parts exist (catalog p.86 "2 Engagement Types"); the catalog does not call the index a hex.')),
 dict(id='conn-mis-ihex',name='MIS Internal Hex (SEVEN, M4)',type='internal-hex',
   claim=C(H,'SEVEN Implant Internal Hex. Ø3.30 NP',extraSrc=[C(H,'M4 Implant Internal Hex. Ø3.30 NP')],
     note='US Internal Hexagon catalog, implant pages.')),
]
# ---- platforms -------------------------------------------------------------------------------------------------
def D(src,mm,q): return dict(mm=mm,src=src,page=find(src,q),quote=q)
def plat(pid,label,claim,diams): return dict(id=pid,label=label,claim=claim,implantDiameters=diams)
CNOTE='Platform from the implant page header of the US Conical Connection catalog. Parts tables list the platform and, separately, the implant lines each part is for.'
def cplat(line,code,name,rows,extra=None,note=CNOTE):
    q=f'{line} Conical Connection {rows[0]}'
    return plat(f'mis-{code}',name,C(K,q,note=note,**({'extraSrc':extra} if extra else {})),[D(K,r.split(' ')[0][1:],f'{line} Conical Connection {r}') for r in rows])
systems=[
 dict(id='sys-mis-c1',manufacturer=M,line='C1 (incl. C1 XD)',productStatus='current',level='bone-level',connectionId='conn-mis-conical',
   claims=[C(K,'MIS provides sharp and sterile XD drills with each C1 implant',note='US Conical Connection catalog Rev.11. C1 XD is the C1 implant supplied with single-use XD drills; it has the same platform table (NP Ø3.30, SP Ø3.75/Ø4.20, WP Ø5) and the same CN- cover screws, so it is entered with C1. Parts tables name the implant line "C1".')],
   notes='Platforms NP (yellow), SP (purple), WP (green). Parts for C1 are listed under "MIS LYNX*/C1" or "MIS LYNX*/C1/V3*" in the catalog; C1 shares its NP, SP and WP parts with MIS LYNX.',
   platforms=[cplat('C1','c1-np','NP (C1, implant Ø3.30)',['Ø3.30 NP'],[C(K,'C1 XD Conical Connection Ø3.30 NP')]),
              cplat('C1','c1-sp','SP (C1, implants Ø3.75 / Ø4.20)',['Ø3.75 SP','Ø4.20 SP'],[C(K,'C1 XD Conical Connection Ø3.75 SP')]),
              cplat('C1','c1-wp','WP (C1, implant Ø5)',['Ø5 WP'],[C(K,'C1 XD Conical Connection Ø5 WP')])]),
 dict(id='sys-mis-lynx',manufacturer=M,line='MIS LYNX',productStatus='current',level='bone-level',connectionId='conn-mis-conical',
   claims=[C(K,'MIS LYNX implant system is not available in Canada',note='US Conical Connection catalog Rev.11.')],
   notes='Platforms NP, SP, WP. Same parts as C1 at each platform (tables list "MIS LYNX*/C1").',
   platforms=[cplat('MIS LYNX','lynx-np','NP (MIS LYNX, implant Ø3.30)',['Ø3.30 NP']),
              cplat('MIS LYNX','lynx-sp','SP (MIS LYNX, implants Ø3.75 / Ø4.20)',['Ø3.75 SP','Ø4.20 SP']),
              cplat('MIS LYNX','lynx-wp','WP (MIS LYNX, implant Ø5)',['Ø5 WP'])]),
 dict(id='sys-mis-v3',manufacturer=M,line='V3',productStatus='current',level='bone-level',connectionId='conn-mis-conical',
   claims=[C(K,'V3 Conical Connection Ø3.30 NP',note='US Conical Connection catalog Rev.11. V3 has no WP: the Ø5 V3 implant is SP.')],
   notes='V3 narrow (NP, color code "VN" in the parts tables) has its own parts (VN- codes), different from the C1/MIS LYNX NP parts (CN- codes). V3 SP shares the CS- parts with C1 and MIS LYNX. The Ø5 V3 implant is SP, not WP.',
   platforms=[cplat('V3','v3-np','NP "VN" (V3, implant Ø3.30)',['Ø3.30 NP'],note=CNOTE+' The parts tables give V3 NP its own color code "VN" (blue) and its own VN- parts (read on the rendered page).'),
              cplat('V3','v3-sp','SP (V3, implants Ø3.90 / Ø4.30 / Ø5)',['Ø3.90 SP','Ø4.30 SP','Ø5 SP'])]),
]
INOTE='Platform from the implant page header of the US Internal Hexagon catalog. The parts tables list parts by platform only (NP/SP/WP, internal hex), with no implant-line column.'
def iplat(line,code,name,rows,extra=None):
    return plat(f'mis-{code}',name,C(H,f'{line} Implant Internal Hex. {rows[0]}',note=INOTE,**({'extraSrc':extra} if extra else {})),[D(H,r.split(' ')[0][1:],f'{line} Implant Internal Hex. {r}') for r in rows])
systems+=[
 dict(id='sys-mis-seven',manufacturer=M,line='SEVEN (incl. SEVEN XD)',productStatus='current',level='bone-level',connectionId='conn-mis-ihex',
   claims=[C(H,'SEVEN XD Implant 4-23',note='US Internal Hexagon catalog Rev.20 (2024); the international Rev.21 (2025) is one revision newer and lists the same digital parts plus NP H=3 ti-bases. SEVEN XD (Ø3.30-Ø5) is SEVEN supplied with single-use drills; same platform headers.')],
   notes='Platforms NP, SP, WP. Digital parts are listed per platform for the whole internal-hex catalog (SEVEN and M4).',
   platforms=[iplat('SEVEN','seven-np','NP (SEVEN, implant Ø3.30)',['Ø3.30 NP'],[C(H,'SEVEN XD Implant Internal Hex. Ø3.30 NP')]),
              iplat('SEVEN','seven-sp','SP (SEVEN, implants Ø3.75 / Ø4.20)',['Ø3.75 SP','Ø4.20 SP'],[C(H,'SEVEN XD Implant Internal Hex. Ø3.75 SP')]),
              iplat('SEVEN','seven-wp','WP (SEVEN, implants Ø5 / Ø6)',['Ø5 WP','Ø6 WP'],[C(H,'SEVEN XD Implant Internal Hex. Ø5 WP')])]),
 dict(id='sys-mis-m4',manufacturer=M,line='M4',productStatus='current',level='bone-level',connectionId='conn-mis-ihex',
   claims=[C(H,'M4 Implant 24-33',note='US Internal Hexagon catalog Rev.20 (2024).')],
   notes='Platforms NP, SP, WP; same digital parts per platform as SEVEN.',
   platforms=[iplat('M4','m4-np','NP (M4, implant Ø3.30)',['Ø3.30 NP']),
              iplat('M4','m4-sp','SP (M4, implants Ø3.75 / Ø4.20)',['Ø3.75 SP','Ø4.20 SP']),
              iplat('M4','m4-wp','WP (M4, implants Ø5 / Ø6)',['Ø5 WP','Ø6 WP'])]),
]
CONN={'c1':'conn-mis-conical','lynx':'conn-mis-conical','v3':'conn-mis-conical','seven':'conn-mis-ihex','m4':'conn-mis-ihex'}
instruments=[]
def F(plat,src,q,**kw):
    return dict(sys='sys-mis-'+plat.split('-')[0],plat='mis-'+plat,**C(src,q,**kw))
def I(iid,kind,name,arts,fits,note=None):
    for f in fits:
        if f.get('checkArticles') is False: continue
        tx=pages(f['src'])[f['page']]
        for a in arts: assert a in tx,(iid,a,f['page'])
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,
        fitsConnectionIds=sorted({CONN[f['plat'][4:].split('-')[0]] for f in fits}),fits=fits,note=note))
# ---- conical: rows read from the US catalog (pages 85-88, checked on the rendered pages) -------------------------
NPC=['c1-np','lynx-np']; SPC=['c1-sp','lynx-sp','v3-sp']; WPC=['c1-wp','lynx-wp']
def many(plats,src,q,**kw): return [F(p,src,q,**kw) for p in plats]
I('inst-mis-cn-tb-ar','ti-base','Ti-Base, anti-rotation, conical NP (C1 / MIS LYNX)',['CN-TB001'],many(NPC,K,'CN-TB001 NP MIS LYNX*/C1 Ø4.2, H=0.5, C=4'),
  note='Only the H=0.5 height is listed for C1/MIS LYNX NP (the H=1.5 and H=3 NP anti-rotation ti-bases are VN-, V3 only). Prosthetic screw MN-S0160.')
I('inst-mis-vn-tb-ar','ti-base','Ti-Base, anti-rotation, conical NP "VN" (V3)',['VN-TB001','VN-TB015','VN-TB030'],[F('v3-np',K,'VN-TB001* NP V3* Ø4.2, H=0.5, C=4')],
  note='Gingival heights 0.5 / 1.5 / 3 mm. Not available in Canada (catalog asterisk). Prosthetic screw MN-S0160.')
I('inst-mis-cs-tb-ar','ti-base','Ti-Base, anti-rotation, conical SP (C1 / MIS LYNX / V3)',['CS-TB001','CS-TB015','CS-TB030'],many(SPC,K,'CS-TB001 SP MIS LYNX*/C1/V3* Ø4.3, H=0.5, C=4'),
  note='Gingival heights 0.5 / 1.5 / 3 mm. Prosthetic screw MD-S0220.')
I('inst-mis-cw-tb-ar','ti-base','Ti-Base, anti-rotation, conical WP (C1 / MIS LYNX)',['CW-TB001','CW-TB015','CW-TB030'],many(WPC,K,'CW-TB001 WP MIS LYNX*/C1 Ø5.7, H=0.5, C=4'),
  note='Gingival heights 0.5 / 1.5 / 3 mm. Prosthetic screw MD-S0220.')
INC='Listed in the Ti-Bases section of the catalog (crown height C=6). The H=0.5 row is on the previous page, so articles are checked over two pages.'
I('inst-mis-cn-in','ti-base','Incisor esthetic Ti abutment (ti-base, C=6), conical NP (C1 / MIS LYNX)',['CN-IN060','CN-IN160','CN-IN360'],
  many(NPC,K,'CN-IN160 NP MIS LYNX*/C1 Ø4.2, H=1.5, C=6',checkArticles=False,extraSrc=[C(K,'CN-IN060 NP MIS LYNX*/C1 Ø4.2, H=0.5, C=6')]),note=INC)
I('inst-mis-vn-in','ti-base','Incisor esthetic Ti abutment (ti-base, C=6), conical NP "VN" (V3)',['VN-IN060','VN-IN160','VN-IN360'],
  [F('v3-np',K,'VN-IN160* NP V3* Ø4.2, H=1.5, C=6',checkArticles=False,extraSrc=[C(K,'VN-IN060* NP V3* Ø4.2, H=0.5, C=6')])],note=INC+' Not available in Canada.')
I('inst-mis-cs-in','ti-base','Incisor esthetic Ti abutment (ti-base, C=6), conical SP (C1 / MIS LYNX / V3)',['CS-IN060','CS-IN160','CS-IN360'],
  many(SPC,K,'CS-IN160 SP MIS LYNX*/C1/V3* Ø4.3, H=1.5, C=6',checkArticles=False,extraSrc=[C(K,'CS-IN060 SP MIS LYNX*/C1/V3* Ø4.3, H=0.5, C=6')]),note=INC+' No WP version.')
FR='Free rotation (non-engaging): for multiple-unit screw-retained work the catalog recommends cementing the bridge intra-orally.'
I('inst-mis-cn-tb002','ti-base','Ti-Base, free rotation, conical NP H=0.5 (C1 / MIS LYNX)',['CN-TB002'],many(NPC,K,'CN-TB002 NP MIS LYNX*/C1 Ø4.25, H=0.5, C=4'),note=FR)
I('inst-mis-cn-tbf15','ti-base','Ti-Base, free rotation, conical NP H=1.5 (CN-TBF15)',['CN-TBF15'],
  [F('c1-np',K,'CN-TBF15 NP C1/V3* Ø4.2, H=1.5, C=4',extraSrc=[C(KI,'CN-TBF15 NP MIS LYNX/C1 Ø4.25, H=1.5, C=4')],note='Row read on the rendered page. The US and the international catalog agree on C1.'),
   F('v3-np',K,'CN-TBF15 NP C1/V3* Ø4.2, H=1.5, C=4',ready=False,extraSrc=[C(KI,'CN-TBF15 NP MIS LYNX/C1 Ø4.25, H=1.5, C=4')],
     note='Conflict: the US catalog (Rev.11) lists CN-TBF15 for "C1/V3*" (Ø4.2), but the international catalog (also Rev.11) lists it for "MIS LYNX/C1" (Ø4.25) and not V3. All other V3 NP parts are VN- codes. Left unconfirmed for Max; MIS LYNX NP is not entered for this part.')],
  note=FR+' CN-TBF30 (NP H=3, C1) is marked "Not available in the USA" and is not entered.')
I('inst-mis-cs-tb-fr','ti-base','Ti-Base, free rotation, conical SP (C1 / MIS LYNX / V3)',['CS-TB002','CS-TBF15','CS-TBF30'],many(SPC,K,'CS-TB002 SP MIS LYNX*/C1/V3* Ø4.3, H=0.5, C=4'),note=FR+' Gingival heights 0.5 / 1.5 / 3 mm.')
I('inst-mis-cw-tb-fr','ti-base','Ti-Base, free rotation, conical WP (C1 / MIS LYNX)',['CW-TB002','CW-TBF15','CW-TBF30'],many(WPC,K,'CW-TB002 WP MIS LYNX*/C1 Ø5.7, H=0.5, C=4'),note=FR+' Gingival heights 0.5 / 1.5 / 3 mm.')
SPN='Scan post, conical connection, L=10, titanium. Prosthetic screw (20 Ncm) MN-S0160 for NP, MD-S0220 for SP/WP.'
I('inst-mis-cn-sp','scan-body','Scan post, conical NP (C1 / MIS LYNX)',['CN-SP102'],many(NPC,K,'CN-SP102 NP MIS LYNX*/C1'),note=SPN)
I('inst-mis-vn-sp','scan-body','Scan post, conical NP "VN" (V3)',['VN-SP102'],[F('v3-np',K,'VN-SP102* NP V3* Scan post, conical')],note=SPN+' Not available in Canada.')
I('inst-mis-cs-sp','scan-body','Scan post, conical SP (C1 / MIS LYNX / V3)',['CS-SP102'],many(SPC,K,'CS-SP102 SP MIS LYNX*/C1/V3* connection'),note=SPN)
I('inst-mis-cw-sp','scan-body','Scan post, conical WP (C1 / MIS LYNX)',['CW-SP102'],many(WPC,K,'CW-SP102 WP MIS LYNX*/C1'),note=SPN)
AN='Digital model analog (for printed models), conical connection, titanium, L=10.'
I('inst-mis-cn-man','analog','Digital model analog, conical NP (C1 / MIS LYNX)',['CN-MAN10'],many(NPC,K,'CN-MAN10 NP MIS LYNX*/C1 Ø3.3, L=10'),note=AN)
I('inst-mis-vn-man','analog','Digital model analog, conical NP "VN" (V3)',['VN-MAN10'],[F('v3-np',K,'VN-MAN10* NP V3* Ø3.3, L=10')],note=AN+' Not available in Canada.')
I('inst-mis-cs-man','analog','Digital model analog, conical SP (C1 / MIS LYNX / V3)',['CS-MAN10'],many(SPC,K,'CS-MAN10 SP MIS LYNX*/C1/V3* Ø3.8, L=10'),note=AN)
I('inst-mis-cw-man','analog','Digital model analog, conical WP (C1 / MIS LYNX)',['CW-MAN10'],many(WPC,K,'CW-MAN10 WP MIS LYNX*/C1 Ø4.6, L=10'),note=AN)
# ---- internal hex: US catalog pages 88-90 (rendered page 88 checked) --------------------------------------------
def ih(pl): return [f'seven-{pl}',f'm4-{pl}']
I('inst-mis-mn-tb-ar','ti-base','Ti-Base, anti-rotation, internal hex NP (standard + concave)',['MN-TB001','MN-TBC15'],many(ih('np'),H,'MN-TB001 NP Ø4.2, H=0.5, C=4',extraSrc=[C(H,'MN-TBC15* NP Ø4.2, H=1.5, C=4')]),
  note='MN-TB001 straight (H=0.5); MN-TBC15 concave emergence (H=1.5, not available in Canada). Prosthetic screw MN-S0160.')
I('inst-mis-md-tb-ar','ti-base','Ti-Base, anti-rotation, internal hex SP (standard + concave)',['MD-TB001','MD-TBC15','MD-TBC30'],many(ih('sp'),H,'MD-TB001 SP Ø4.3, H=0.5, C=4',extraSrc=[C(H,'MD-TBC15* SP Ø4.3, H=1.5, C=4')]),
  note='MD-TB001 straight (H=0.5); MD-TBC15 / MD-TBC30 concave emergence (H=1.5 / 3, not available in Canada). Prosthetic screw MD-S0220.')
I('inst-mis-mw-tb-ar','ti-base','Ti-Base, anti-rotation, internal hex WP (standard + concave)',['MW-TB001','MW-TBC15','MW-TBC30'],many(ih('wp'),H,'MW-TB001 WP Ø5.7, H=0.5, C=4',extraSrc=[C(H,'MW-TBC15* WP Ø5.7, H=1.5, C=4')]),
  note='MW-TB001 straight (H=0.5); MW-TBC15 / MW-TBC30 concave emergence (H=1.5 / 3, not available in Canada). Prosthetic screw MD-S0220.')
FRI='Free rotation (non-engaging), for multiple-unit work.'
I('inst-mis-mn-tb-fr','ti-base','Ti-Base, free rotation, internal hex NP (standard + concave)',['MN-TB002','MN-FTB15'],many(ih('np'),H,'MN-TB002 NP Ø4, H=0.5, C=4'),note=FRI+' MN-FTB15 is the concave H=1.5 version (not available in Canada).')
I('inst-mis-md-tb-fr','ti-base','Ti-Base, free rotation, internal hex SP (standard + concave)',['MD-TB002','MD-FTB15','MD-FTB30'],many(ih('sp'),H,'MD-TB002 SP Ø4.3, H=0.5, C=4'),note=FRI+' MD-FTB15 / MD-FTB30 are concave (not available in Canada).')
I('inst-mis-mw-tb-fr','ti-base','Ti-Base, free rotation, internal hex WP (standard + concave)',['MW-TB002','MW-FTB15','MW-FTB30'],many(ih('wp'),H,'MW-TB002 WP Ø5.7, H=0.5, C=4'),note=FRI+' MW-FTB15 / MW-FTB30 are concave (not available in Canada).')
I('inst-mis-mn-in','ti-base','Incisor esthetic Ti abutment (ti-base, C=6), internal hex NP',['MN-IN060'],many(ih('np'),H,'MN-IN060 NP Ø4.2, H=0.5, C=6'),note='Listed in the Ti-Bases section of the catalog.')
I('inst-mis-md-in','ti-base','Incisor esthetic Ti abutment (ti-base, C=6), internal hex SP',['MD-IN060'],many(ih('sp'),H,'MD-IN060 SP Ø4.3, H=0.5, C=6'),note='Listed in the Ti-Bases section of the catalog. No WP version.')
SPI='Scan post, internal hex, L=10, titanium (also sold as scan post kit MK-0056). Prosthetic screw (20 Ncm) MN-S0160 for NP, MD-S0220 for SP/WP.'
I('inst-mis-mn-sp','scan-body','Scan post, internal hex NP',['MN-SP102'],many(ih('np'),H,'MN-SP102 NP MD-SP102 SP L=10 Scan post, internal hex.'),note=SPI)
I('inst-mis-md-sp','scan-body','Scan post, internal hex SP',['MD-SP102'],many(ih('sp'),H,'MD-SP102 SP L=10 Scan post, internal hex.'),note=SPI)
I('inst-mis-mw-sp','scan-body','Scan post, internal hex WP',['MW-SP102'],many(ih('wp'),H,'Scan post, internal hex. Titanium MW-SP102 WP'),note=SPI)
ANI='Digital model analog (for printed models), internal hex, titanium, L=10.'
I('inst-mis-mn-man','analog','Digital model analog, internal hex NP',['MN-MAN10'],many(ih('np'),H,'MN-MAN10 NP Ø3.30, L=10',extraSrc=[C(HI,'MN-MAN10')]),note=ANI)
I('inst-mis-md-man','analog','Digital model analog, internal hex SP',['MD-MAN10'],many(ih('sp'),H,'MD-MAN10 SP Ø3.80, L=10',extraSrc=[C(HI,'MD-MAN10')]),note=ANI)
I('inst-mis-mw-man','analog','Digital model analog, internal hex WP',['MW-MAN10'],many(ih('wp'),H,'MW-MAN10 WP Ø4.60, L=10',extraSrc=[C(HI,'MW-MAN10')]),note=ANI)
# ---- driver: 0.05 inch hex, listed with the prosthetic screws in both Prosthetic Options brochures ---------------
DRV=['MT-RDM30','MT-RDS30','MT-RDL30','MT-RDE30','MT-SM005','MT-LM005']
DQ='MT-RDM30 MT-RDS30 MT-RDL30 MT-RDE30 MT-SM005 MT-LM005'
SEC='Prosthetic Screws and Drivers'
I('inst-mis-driver-005','driver','Driver for 0.05 inch hex (extra-short / short / long / extra-long; short and long motor adapters)',DRV,
  [F(p,KO,DQ,section=SEC,extraSrc=[C(K,'MT-RDS30 L=21.3 Short driver for 0.05 inch hex.')],
     note='Conical Prosthetic Options (US, Rev.15) page "Prosthetic Screws and Drivers": the prosthetic screws MN-S0160 (NP) and MD-S0220 are shown with these 0.05 inch hex drivers.')
   for p in NPC+SPC+WPC+['v3-np']]+
  [F(p,HO,DQ,section=SEC,extraSrc=[C(H,'MT-RDS30 L=21.3 Short driver for 0.05 inch hex.')],
     note='Internal Hex Prosthetic Options (MC-RIHTE Rev.16; no US edition was found) page "Prosthetic Screws and Drivers": the prosthetic screws MN-S0160 (NP) and MD-S0220 are shown with these 0.05 inch hex drivers.')
   for p in ih('np')+ih('sp')+ih('wp')],
  note='One driver size for all MIS conical and internal-hex prosthetic screws in these brochures. Final torque per the catalog: 30 Ncm (ti-bases), 20 Ncm (scan posts).')
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/83-mis.json','w'),indent=1,ensure_ascii=False)
print('systems',len(systems),'platforms',sum(len(s['platforms']) for s in systems),'instruments',len(instruments))
