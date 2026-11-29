# Hiossen (US) entries, Stage 2 group 2. Primary: Hiossen Implant 2026 Product Catalog, US edition (PC26HPCLTR2.0).
# Digital parts are on pp.117-123; tables on pp.48, 118, 119, 121 and 122 were read on the rendered pages.
# Osstem names (KS = EK, TS = ET) appear in this catalog only as column labels such as "EK/KS" and "ET/TS" in a
# screw-removal kit; the catalog does not state in words that they are the same connection, so they are not used in
# line names. SS and EM have no digital parts in the catalog's Digital Prosthetics section and are not entered.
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
H='src-g2-hi-01'; HB='src-g2-hi-02'; M='Hiossen'
OSN='Osstem names not confirmed in this document: the catalog shows "EK/KS" and "ET/TS" only as column labels in a screw-removal kit and does not say in words that Osstem KS / TS are the same connection.'
conns=[
 dict(id='conn-hi-ek',name='Hiossen EK (internal hex, 15° taper, 2.1 hex)',type='conical-hex',
   claim=C(H,'implant with an internal hex 15° tapered',6,extraSrc=[C(H,'Connection - Regular only (2.1 hex single platform)',6)],
     note='Single platform (2.1 hex) for every EK diameter. Same hex size as the ET Mini platform but a different taper (15° vs 11°), so EK and ET parts are listed separately. '+OSN)),
 dict(id='conn-hi-et',name='Hiossen ET (internal hex, 11° taper; Mini 2.1 / Regular 2.5 hex)',type='conical-hex',
   claim=C(H,'an internal hex 11° tapered',7,extraSrc=[C(H,'level with 11° Morse taper internal hex connection',49)],
     note='Two prosthetic platforms: Mini (hex 2.1) and Regular (hex 2.5). '+OSN)),
]
ETMAP='Platform Mini Regular Ultra-Wide Hex Hex 2.1 Hex 2.5 Hex 2.5 F F3.2 - Narrow F3.5 F4.0 F4.5 F5.0 F5.5 F6.0 F7.0'
EKMAP='Platform Single Hex Hex 2.1 F F3.3 F3.5 F4.0 F4.5 F5.0 F5.5 F6.0 F7.0'
def D(mm,q,pg): return dict(mm=mm,**C(H,q,pg))
systems=[
 dict(id='sys-hi-ek',manufacturer=M,line='EK',productStatus='current',level='bone-level',connectionId='conn-hi-ek',
   claims=[C(H,'Connection - Regular only (2.1 hex single platform)',6,note='Current US catalog PC26HPCLTR2.0 (07/2026). '+OSN)],
   notes='One prosthetic platform (2.1 hex) for all EK diameters Ø3.3-7.0. Some parts still differ by implant diameter: the digital lab analog has one code for Ø3.3/3.5 implants (EKDLA350) and one for Ø4.0 and up (EKDLA400), and Ø3.3/3.5 implants use their own cover screws.',
   platforms=[dict(id='hi-ek',label='Single platform, 2.1 hex (EK, all diameters)',
     claim=C(H,EKMAP,14,note='EK implant table: one "Single" platform column, Hex 2.1, for F3.3 to F7.0. Row read on the rendered page.'),
     implantDiameters=[D(m,EKMAP,14) for m in ['3.3','3.5','4.0','4.5','5.0','5.5','6.0','7.0']])]),
 dict(id='sys-hi-et',manufacturer=M,line='ET (ET III, ET IV)',productStatus='current',level='bone-level',connectionId='conn-hi-et',
   claims=[C(H,'Mini platform prosthetic parts for Ø3.2 & Ø3.5 implants are yellow',51,note='Current US catalog PC26HPCLTR2.0 (07/2026). '+OSN)],
   notes='Two platforms: Mini (hex 2.1) for Ø3.2 and Ø3.5 implants, Regular (hex 2.5) for Ø4.0 and up. The implant tables label Ø6.0/7.0 "Ultra-Wide", but with the same Hex 2.5, and the ET brochure names only two connection options (Mini, Regular); the digital parts table has only Mini and Regular. Ø3.2 (Narrow) implants take Mini parts except cover screw, mount and lab analog (the Ø3.2 lab analog has its own code).',
   platforms=[
     dict(id='hi-et-m',label='Mini, hex 2.1 (ET Ø3.2 / Ø3.5)',
       claim=C(H,'Mini platform prosthetic parts for Ø3.2 & Ø3.5 implants are yellow',51,extraSrc=[C(HB,'Mini Ø2.8, hex 2.1',4)],
         note='ET III implant table (p.48, rendered page): Mini = Hex 2.1 for F3.2 (Narrow) and F3.5.'),
       implantDiameters=[D(m,ETMAP,48) for m in ['3.2','3.5']]),
     dict(id='hi-et-r',label='Regular, hex 2.5 (ET Ø4.0-7.0, incl. Ultra-Wide)',
       claim=C(H,ETMAP,48,extraSrc=[C(HB,'Regular Ø3.35, hex 2.5',4)],
         note='ET III implant table (rendered page): Regular F4.0-F5.5 and "Ultra-Wide" F6.0/F7.0 all Hex 2.5. The ET brochure lists only two connection options, Mini (hex 2.1) and Regular (hex 2.5), so Ultra-Wide implants are taken as the Regular platform. This is an inference; Max may want to confirm.',ready=False),
       implantDiameters=[D(m,ETMAP,48) for m in ['4.0','4.5','5.0','5.5','6.0','7.0']])]),
]
CN={'sys-hi-ek':'conn-hi-ek','sys-hi-et':'conn-hi-et'}
EK=('sys-hi-ek','hi-ek'); EM=('sys-hi-et','hi-et-m'); ER=('sys-hi-et','hi-et-r')
instruments=[]
def F(sp,q,pg,**kw): return dict(sys=sp[0],plat=sp[1],section=None,**C(H,q,pg,**kw))
def I(iid,kind,name,arts,fits,note=None):
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,fitsConnectionIds=sorted({CN[f['sys']] for f in fits}),fits=fits,note=note))
SB=[C(H,'A digital impression coping for',118)]
I('inst-hi-ek-scanbody','scan-body','Scan Body EK (short 8 mm / long 12 mm)',['EKNSBSTH','EKNSBLTH'],
  [F(EK,'EKNSBSTH EKNSBLTH',118,extraSrc=SB,note='Row "EK System" of the Scan Body table (rendered page). Includes Ti screw; tighten with a 1.2 hex hand driver.')])
I('inst-hi-et-m-scanbody','scan-body','Scan Body ET Mini (short 8 mm / long 12 mm, yellow screw)',['ETNSBMSTH','ETNSBMLTH'],
  [F(EM,'ETNSBMSTH ETNSBMLTH',118,extraSrc=SB,note='Row "ET System Mini, Screw Coloring: Yellow" (rendered page).')])
I('inst-hi-et-r-scanbody','scan-body','Scan Body ET Regular (short 8 mm / long 12 mm, green screw)',['ETNSBRSTH','ETNSBRLTH'],
  [F(ER,'ETNSBRSTH ETNSBRLTH',118,extraSrc=SB,note='Row "ET System Regular, Screw Coloring: Green" (rendered page).')])
SHN='A healing abutment with scan-body function: the indents on its head identify its size. Each length has its own abutment screw (cannot be mixed).'
SHQ=[C(H,'Healing Abutment with scan body function',119)]
I('inst-hi-ek-scanhealing','scan-body','Scan Healing Abutment EK (Ø4.0-6.0, H 4/5/7/9)',[f'EKSHA{d}{h}TH' for d in ['40','45','50','60'] for h in '4579'],
  [F(EK,'Ø4.0 EKSHA404TH',119,extraSrc=SHQ,note='EK block of the table (rendered page).')],note=SHN)
I('inst-hi-et-m-scanhealing','scan-body','Scan Healing Abutment ET Mini (Ø4.0, H 4/5/7/9)',[f'TSSHA40{h}MTH' for h in '4579'],
  [F(EM,'Ø4.0 TSSHA404MTH',119,extraSrc=SHQ,note='Block marked "M Mini" (rendered page); codes end in MTH.')],note=SHN)
I('inst-hi-et-r-scanhealing','scan-body','Scan Healing Abutment ET Regular (Ø4.5-6.0, H 4/5/7/9)',[f'TSSHA{d}{h}RTH' for d in ['45','50','60'] for h in '4579'],
  [F(ER,'Ø4.5 TSSHA454RTH',119,extraSrc=SHQ,note='Block marked "R Regular" (rendered page); codes end in RTH.')],note=SHN)
CER='The Link Abutment page does not name the implant system; its Mini / Regular rows carry the ET platform marks (M / R) and the matching scan-post screws are ET abutment screws (ETABSML / ETABSSL). EK has no Mini / Regular platforms. Read on the rendered page; not stated in words, so not marked ready.'
I('inst-hi-et-m-cerecscanpost','scan-body','Scan Post Mini + Scan Body (for CEREC, ET Mini)',['HGCSPMHL','HGCSBG'],
  [F(EM,'HGCSPMHL HGCSPRHL',122,ready=False,note='Mini column. '+CER,extraSrc=[C(H,'Library NB B 3.4',122)])],
  note='Scan post plus the CEREC scan body HGCSBG (10 per pack), which is also used on the Link Abutment.')
I('inst-hi-et-r-cerecscanpost','scan-body','Scan Post Regular + Scan Body (for CEREC, ET Regular)',['HGCSPRHL','HGCSBG'],
  [F(ER,'HGCSPMHL HGCSPRHL',122,ready=False,note='Regular column. '+CER,extraSrc=[C(H,'Library NB B 3.4',122)])],
  note='Scan post plus the CEREC scan body HGCSBG (10 per pack), which is also used on the Link Abutment.')
I('inst-hi-et-m-link','ti-base','Link Abutment for CEREC, Mini, Hex / Non-Hex (ET Mini)',['HGCTBMHW','HGCTBMNW'],
  [F(EM,'Mini HGCTBMHW HGCTBMNW',122,ready=False,note=CER,extraSrc=[C(H,'Library NB B 3.4',122)])],
  note='Titanium base for a CEREC-milled zirconia abutment; 20 Ncm (Mini). CEREC library "NB B 3.4".')
I('inst-hi-et-r-link','ti-base','Link Abutment for CEREC, Regular, Hex / Non-Hex (ET Regular)',['HGCTBRHW','HGCTBRNW'],
  [F(ER,'Regular HGCTBRHW HGCTBRNW',122,ready=False,note=CER,extraSrc=[C(H,'Library NB B 3.4',122)])],
  note='Titanium base for a CEREC-milled zirconia abutment; 30 Ncm (Regular). CEREC library "NB B 3.4".')
DLA=[C(H,'(e.g., 3D-Printed Model)',121)]
DLN='Digital lab analog for 3D-printed models; seat it with the Reamer Drill and Positioning Jig listed on the same page.'
I('inst-hi-ek-dla350','analog','Digital Lab Analog EK, for Ø3.3 / Ø3.5 implants',['EKDLA350'],
  [F(EK,'EKDLA350 EKDLA400',121,extraSrc=DLA+[C(H,'D Ø3.3 / 3.5 D Ø4.0 & Above',121)],note='EK row, column "D Ø3.3 / 3.5" (rendered page). EK has one platform, but the analog is chosen by implant diameter.')],note=DLN)
I('inst-hi-ek-dla400','analog','Digital Lab Analog EK, for Ø4.0 and wider implants',['EKDLA400'],
  [F(EK,'EKDLA350 EKDLA400',121,extraSrc=DLA+[C(H,'D Ø3.3 / 3.5 D Ø4.0 & Above',121)],note='EK row, column "D Ø4.0 & Above" (rendered page). EK has one platform, but the analog is chosen by implant diameter.')],note=DLN)
I('inst-hi-et-m-dla300','analog','Digital Lab Analog ET Mini, for Ø3.2 implants',['TSDLA300'],
  [F(EM,'Ø3.2 TSDLA300',121,extraSrc=DLA,note='ET row "Ø3.2", Mini column (rendered page). The ET catalog says Ø3.2 implants use Mini parts except cover screw, mount and lab analog.')],note=DLN)
I('inst-hi-et-m-dla350','analog','Digital Lab Analog ET Mini, for Ø3.5 implants',['TSDLA350'],
  [F(EM,'Ø3.5 TSDLA350',121,extraSrc=DLA,note='ET row "Ø3.5", Mini column (rendered page).')],note=DLN)
I('inst-hi-et-r-dla400','analog','Digital Lab Analog ET Regular',['TSDLA400'],
  [F(ER,'Regular - TSDLA400',121,extraSrc=DLA,note='ET row "Regular", Regular column (rendered page).')],note=DLN)
DRV=['HAHD12MSH','HAHD12SH','HAHD12MH','HAHD12LH','HAHD12EH','HTRHD12MS','HTRHD12S','HTRHD12M','HTRHD12L','HTRHD12SE']
I('inst-hi-hexdriver12','driver','1.2 Hex Hand Driver / 1.2 Hex Torque Driver',DRV,
  [F(sp,'Short (13) HAHD09SH HAHD12SH',192,extraSrc=[C(H,'Tighten with a 1.2 hex hand driver',118),C(H,'Torque using a 1.2 hex driver',122)],
     note='Hand Driver and Torque Driver tables, 1.2 Hex column. The catalog names the 1.2 hex driver for the scan bodies, analogs and Link Abutments; the driver table lists healing abutment, UCLA and cemented abutment screws for 1.2 hex.') for sp in (EK,EM,ER)],
  note='Lengths Ex.Short to Ex.Long. The 0.9 hex drivers on the same page are for other screws.')
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/80-hiossen.json','w'),indent=1,ensure_ascii=False)
print(len(systems),sum(len(s['platforms']) for s in systems),len(instruments))
