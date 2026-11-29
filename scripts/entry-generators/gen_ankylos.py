# Ankylos C/X entries (Dentsply Sirona), Stage 2 group 2. Primary: the 2024 Product Catalog 32671089-USX-2407
# (provided by Max) and the Prosthetic Manual 32670024-USX-2402 (text export without page markers: cited by section).
# The manual says one tapered TissueCare connection fits all implant diameters, that C/ parts are non-indexed and /X
# parts are indexed, and that Ankylos plus implants (legacy) take only C/-marked components. So Ankylos plus is a
# separate legacy system/connection that only C/-marked parts (and the 1.0 mm hex driver) are entered for.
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
            if "=====[PAGE " not in t: out["section"]=norm(t); continue
            p=re.split(r'=====\[PAGE (\d+)\]=====',t)
            for i in range(1,len(p),2): k=int(p[i]); out[k]=(out[k]+' ¦ ' if k in out else '')+norm(p[i+1])
        _pc[src]=out
    return _pc[src]
def find(src,s):
    n=norm(s); assert len(n.split(' '))<25,f'quote too long: {s}'
    for pg,tx in sorted(pages(src).items(),key=lambda x:str(x[0]).zfill(5)):
        if n in tx: return pg
    raise SystemExit(f'"{s}" not found in {src}')
def C(src,q,**kw):
    d=dict(src=src,page=find(src,q),quote=q,**kw)
    if d.get('section'): assert norm(d['section']) in pages(src)[d['page']],d['section']
    return d
CAT,MAN,QG='src-g2-ak-catalog','src-g2-ak-manual','src-g2-ak-03'
M='Dentsply Sirona'
PLUS='Restorations using Ankylos plus implants are only possible using components with the C/ marking.'
PCON='Prosthetic concept'
conns=[
 dict(id='conn-ak-cx',name='Ankylos TissueCare tapered connection, C/X (taper + optional six-position index)',type='conical',
   claim=C(MAN,'The tapered Ankylos TissueCare connection provides both options with optimal stability and rotation locking.',section='Indexing option',
     note='C/ parts use the taper only (free rotation); /X parts use the index (six positions); C/X parts work either way.')),
 dict(id='conn-ak-plus',name='Ankylos plus (tapered connection, C/ components only)',type='conical',
   claim=C(MAN,PLUS,section=PCON,note='Legacy Ankylos plus implants: only C/-marked (non-indexed) components; /X and C/X parts are not for plus.')),
]
def D(mm,q): return dict(mm=mm,src=CAT,page=find(CAT,q),quote=q)
FREE='tapered connection, identical for all implant diameters, every Ankylos prosthetic abutment fits into every implant of any diameter'
systems=[
 dict(id='sys-ak-cx',manufacturer=M,line='Ankylos C/X',productStatus='current',level='bone-level',connectionId='conn-ak-cx',
   claims=[C(CAT,'Ankylos C/X Implant2 (sterile)',note='2024 Product Catalog 32671089-USX-2407, implant table p.5 (A Ø3.5, B Ø4.5, C Ø5.5, D Ø7; D row read on the rendered page).')],
   notes='One prosthetic connection for all implant diameters (A, B, C, D). C/ parts: non-indexed; /X parts: indexed (six positions); C/X parts: either.',
   platforms=[dict(id='ak-cx',label='Single connection for all diameters (Ankylos C/X: A, B, C, D)',
     claim=C(MAN,FREE,section='Freely combinable',extraSrc=[C(MAN,'All components marked C/X, C/ or /X will fit Ankylos C/X.',section=PCON)],
       note='Prosthetic Manual USX-2402, cited by section (text export without page numbers).'),
     implantDiameters=[D('3.5','A6.6 A8 A9.5 A11 A14 A17 Ø 3.5 mm'),D('4.5','B6.6 B8 B9.5 B11 B14 B17 Ø 4.5 mm'),
                       D('5.5','C6.6 C8 C9.5 C11 C14 C17 Ø 5.5 mm'),D('7.0','D8 D9.5 D11 D14 Ø 7 mm')])]),
 dict(id='sys-ak-plus',manufacturer=M,line='Ankylos plus (legacy, C/ parts only)',productStatus='discontinued-still-restored',level='bone-level',connectionId='conn-ak-plus',
   claims=[C(MAN,PLUS,section=PCON,ready=False,note='Status is inferred, not sourced: Ankylos plus implants are not in the 2024 catalog, and the manual names them only for this restriction. No document says Ankylos plus is discontinued.')],
   notes='Only parts marked C/ fit Ankylos plus. Do not use /X or C/X parts (including the C/X printed model analog and indexed scan bodies).',
   platforms=[dict(id='ak-plus',label='Ankylos plus (C/ components only)',claim=C(MAN,PLUS,section=PCON),implantDiameters=[])]),
]
instruments=[]
def I(iid,kind,name,arts,fits,note=None):
    for f in fits:
        if f.get('checkArticles') is False: continue
        tx=pages(f['src'])[f['page']]
        for a in arts: assert a in tx,(iid,a,f['page'])
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,
        fitsConnectionIds=sorted({'conn-ak-cx' if f['sys']=='sys-ak-cx' else 'conn-ak-plus' for f in fits}),fits=fits,note=note))
def CX(q,**kw): return dict(sys='sys-ak-cx',plat='ak-cx',**C(CAT,q,**kw))
def PL(q,**kw): return dict(sys='sys-ak-plus',plat='ak-plus',**C(CAT,q,extraSrc=[C(MAN,PLUS,section=PCON)],**kw))
NUS=' The 2023 US quick guide (32672809-USX-2309) says "Ankylos TitaniumBase is not available in US."'
I('inst-ak-tibase-c','ti-base','Ankylos TitaniumBase C/ and C/ high (non-indexed)',['3102 2642','3102 2652'],
  [CX('3102 2642 TitaniumBase C/'),PL('3102 2642 TitaniumBase C/',note='C/-marked, so it fits Ankylos plus per the manual rule.')],
  note='Head height 4.0 mm, collar 1.0 (C/) or 2.0 (C/ high); two flattened sides. Tighten with the Hex Driver 1.0 mm at 15 Ncm.'+NUS)
I('inst-ak-tibase-x','ti-base','Ankylos TitaniumBase /X and /X high (indexed)',['3102 2646','3102 2656'],
  [CX('3102 2646 TitaniumBase /X',extraSrc=[C(QG,'3102 2642 3102 2652 3102 2646 3102 2656')])],
  note='Indexed (six positions): Ankylos C/X only, not Ankylos plus.'+NUS)
SB='PEEK copy of the TitaniumBase for scanning the abutment geometry on the model (no scan spray needed).'
I('inst-ak-scanbase-c','scan-body','Ankylos ScanBase C/ and C/ high (model scanning)',['3102 2644','3102 2654'],
  [CX('3102 2644 ScanBase C/'),PL('3102 2644 ScanBase C/',note='C/-marked, so it fits Ankylos plus per the manual rule.')],note=SB)
I('inst-ak-scanbase-x','scan-body','Ankylos ScanBase /X and /X high (model scanning)',['3102 2648','3102 2658'],[CX('3102 2648 ScanBase /X')],note=SB+' Indexed: C/X only.')
I('inst-ak-scanbody','scan-body','Ankylos ScanBody (implant level, intraoral and model scan)',['6802 0500'],
  [CX('6802 0500 Ankylos ScanBody',extraSrc=[C(CAT,'For implant level digital impressions.')],note='Catalog index line; scan components table p.57 read on the rendered page.')],
  note='Titanium alloy; suitable for subcrestally placed implants. Instrument: ScanBody Driver 6802 0510. Its C/ or /X marking is not stated, so it is not entered for Ankylos plus.')
I('inst-ak-ioflo','scan-body','Atlantis IO FLO for Ankylos (indexed), intraoral scan body',['35235'],
  [CX('35235 Atlantis IO FLO indexed',note='Catalog index line; scan components table p.57 read on the rendered page.')],
  note='Indexed, so not for Ankylos plus. Instrument: Hex Driver.')
I('inst-ak-flo-ni','scan-body','Atlantis FLO for Ankylos (non-indexed), lab scan body',['34583'],
  [CX('34583 Atlantis FLO non-indexed',note='Catalog index line; scan components table p.57 read on the rendered page.')],
  note='Model scanning only. Instrument: Atlantis FLO screwdriver 34601. Not marked C/ in the catalog, so not entered for Ankylos plus. The indexed Atlantis FLO is listed as 34593, the same number the EV catalog gives Atlantis FLO P-01 (XS); not entered until Dentsply clarifies.')
I('inst-ak-pma','analog','Printed Model Analog - Ankylos C/X',['6802 0098'],
  [CX('6802 0098 Printed Model Analog - Ankylos C/X',extraSrc=[C(CAT,'Printed Model Analog – Ankylos C/X Implant Analog')])],
  note='For printed models. Marked C/X, so it is not entered for Ankylos plus.')
I('inst-ak-analog-c','analog','Ankylos Balance C/ Implant Analog (conventional model)',['3104 5270'],
  [PL('3104 5270 Balance C/ Implant',note='No C/-marked printed-model analog is listed, so the conventional C/ analog is entered for Ankylos plus. It is a conventional (stone-model) analog.')],
  note='Non-indexed implant analog. For Ankylos C/X use the printed model analog for digital models.')
DR=['3103 3400','3103 3455','3103 3456']
DQ='ratchet and the Hex Driver 1.0 mm'
I('inst-ak-hex10','driver','Ankylos Hexagon Screwdriver 1 mm and Screwdriver Insert 1.0 mm hexagon (long / short)',DR,
  [dict(sys=s,plat=p,**C(CAT,'Order no. 3103 3455 3103 3456',extraSrc=[C(CAT,'Screwdriver,6 1 mm'),C(MAN,DQ,section='Placing the TitaniumBase Abutment')],
     note='Prosthetic instruments page (read on the rendered page): 3103 3400 Hexagon Screwdriver 1 mm; 3103 3455 / 3103 3456 Screwdriver Insert 1.0 mm hexagon. The manual tightens the TitaniumBase screw with the Hex Driver 1.0 mm at 15 Ncm.'
       +(' For Ankylos plus: the driver for the C/ TitaniumBase screw.' if p=='ak-plus' else '')))
   for s,p in [('sys-ak-cx','ak-cx'),('sys-ak-plus','ak-plus')]],
  note='Handles 3103 3410 / 3103 3415 take the inserts. Ratchet inserts 1.0 mm hex 3103 3625 / 3103 3628 are listed in the 2023 quick guide.')
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/85-ankylos.json','w'),indent=1,ensure_ascii=False)
print('systems',len(systems),'platforms',sum(len(s['platforms']) for s in systems),'instruments',len(instruments))
