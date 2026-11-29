# BioHorizons entries, Stage 2 group 1: Internal (3.0/3.5/4.5/5.7) and Tapered Pro Conical (Narrow/Regular).
# Tapered Tissue Level is NOT entered yet: same platform sizes but a different (45° conical) seat, and the catalog says
# the implant analogs are "Not intended for use with tissue-level implants".
import json,re
SRC={x['id']:x for x in json.load(open('data/entries/sources.json'))}
_pc={}
def find(src,s):
    if src not in _pc:
        out={}
        for f in (SRC[src]['textFile'],SRC[src]['textFile'].replace('.txt','.raw.txt')):
            t=open(f).read(); p=re.split(r'=====\[PAGE (\d+)\]=====',t)
            for i in range(1,len(p),2): out[int(p[i])]=out.get(int(p[i]),'')+' ¦ '+re.sub(r'\s+',' ',p[i+1])
        _pc[src]=out
    for pg,tx in sorted(_pc[src].items()):
        if s in tx: return pg
    raise SystemExit(f'"{s}" not found in {src}')
def C(src,q,**kw): return dict(src=src,page=find(src,q),quote=q,**kw)
L='src-bh-prosthetic-l02008'; K='src-bh-conical-l02092'; M='BioHorizons'
conns=[
 dict(id='conn-bh-internal',name='BioHorizons Internal (internal hex)',type='internal-hex',
   claim=C('src-fda-k182070','internal hex-connection mating',ready=False,
     note='BioHorizons\' own 510(k) (Tapered IM), comparison table; the auditor should confirm the column is the BioHorizons device. The prosthetic catalog itself describes a "conical connection" seal at the platform, without naming the hex.',
     extraSrc=[C(L,'The conical connection includes a small space')])),
 dict(id='conn-bh-conical',name='BioHorizons Tapered Pro Conical (conical with six cams)',type='conical',
   claim=C('src-fda-k240187','Internally, the implant features a deep conical prosthetic connection between implants and abutments with six anti-rotation cams',
     note='Six cams in the implant mate with three cams on the parts; not a hex. Different from the BioHorizons Internal connection.')),
]
TI='Tapered Internal Implant System Prosthetic connection 3.0mm 3.0mm 3.5mm 4.5mm 5.7mm Body diameter 3.0mm 3.4mm 3.8mm 4.6mm 5.8mm'
ROWS={'ti':TI,'plus':'Tapered Internal Plus Implant System Prosthetic connection 3.0mm 3.5mm 4.5mm Body diameter 3.8mm 4.6mm 5.8mm',
      'pro':'Tapered Pro Implant System Prosthetic connection 3.0mm 3.5mm 3.5mm 4.5mm Body diameter 3.8mm 4.2mm 4.6mm 5.2mm'}
LN={'30':['ti','plus','pro'],'35':['ti','plus','pro'],'45':['ti','plus','pro'],'57':['ti']}
MAP={'30':'Read from the table: Tapered Internal Ø3.0 and Ø3.4 bodies; Tapered Internal Plus Ø3.8; Tapered Pro Ø3.8.',
     '35':'Read from the table: Tapered Internal Ø3.8; Tapered Internal Plus Ø4.6; Tapered Pro Ø4.2 and Ø4.6.',
     '45':'Read from the table: Tapered Internal Ø4.6; Tapered Internal Plus Ø5.8; Tapered Pro Ø5.2.',
     '57':'Read from the table: Tapered Internal Ø5.8 only.'}
PL={'30':'3.0','35':'3.5','45':'4.5','57':'5.7'}
systems=[
 dict(id='sys-bh-internal',manufacturer=M,line='Tapered Internal, Tapered Plus, Tapered Pro (Internal)',productStatus='current',level='bone-level',connectionId='conn-bh-internal',
   claims=[C(L,'Tapered Internal Plus Implant System',note='Current prosthetic catalog L02008 REV O (Aug 2026), platform identification page, which also lists Tapered Pro and Tapered Tissue Level.')],
   notes='Platforms are color-coded: 3.0 (yellow), 3.5 (green), 4.5 (blue), 5.7 (gray) per BioHorizons. Pick the platform from the implant label or record, not from the body diameter: the same body diameter maps to different platforms in Tapered Internal, Tapered Internal Plus and Tapered Pro (catalog p.39 has a table for each). Tapered Tissue Level uses the same sizes but is not covered here.',
   platforms=[dict(id=f'bh-{k}',label=f'{PL[k]} mm prosthetic platform (BioHorizons Internal)',
       claim=C(L,ROWS[LN[k][0]],extraSrc=[C(L,ROWS[x]) for x in LN[k][1:]],
         note='Platform identification table. The platform is the prosthetic connection, not the implant body: the same body diameter maps to different platforms in different lines (e.g. a Ø4.6 body is the 4.5 platform in Tapered Internal but the 3.5 platform in Tapered Internal Plus and Tapered Pro). '+MAP[k]),
       implantDiameters=[]) for k in ['30','35','45','57']]),
 dict(id='sys-bh-proconical',manufacturer=M,line='Tapered Pro Conical',productStatus='current',level='bone-level',connectionId='conn-bh-conical',
   claims=[C(K,'The Tapered Pro Conical system uses only two prosthetic',note='Current catalog L02092 REV I (Nov 2026).')],
   notes='Two platforms, Narrow and Regular; the catalog has a chart mapping each implant body size to its platform.',
   platforms=[dict(id='bh-pc-n',label='Narrow (Tapered Pro Conical)',claim=C(K,'CNILA Narrow Single unit'),implantDiameters=[]),
              dict(id='bh-pc-r',label='Regular (Tapered Pro Conical)',claim=C(K,'CRILA Regular Single unit'),implantDiameters=[])]),
]
instruments=[]
def I(iid,kind,name,arts,fits,note=None,conn='conn-bh-internal'):
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,fitsConnectionIds=[conn],fits=fits,note=note))
for k,code in [('30','TP3'),('35','PY'),('45','PG'),('57','PB')]:
    plat=f'bh-{k}'; pl=f'{PL[k]}mm platform'
    I(f'inst-bh-{k}-tsb','scan-body',f'Titanium Scan Body {PL[k]}',[f'{code}TSB'],[dict(sys='sys-bh-internal',plat=plat,**C(L,f'{code}TSB {pl}'))],note='For tabletop or intraoral scanning. Includes abutment screw PXMUAS.')
    I(f'inst-bh-{k}-psa','scan-body',f'PEEK Scan Abutment {PL[k]}',[f'{code}PSA'],[dict(sys='sys-bh-internal',plat=plat,**C(L,f'{code}PSA {pl}'))])
    I(f'inst-bh-{k}-ia','analog',f'Implant Analog {PL[k]} (cast or printed model)',[f'{code}IA',f'{code}IA25'],[dict(sys='sys-bh-internal',plat=plat,**C(L,f'{code}IA {code}IA25 {pl}'),extraSrc=[C(L,'Use in the lab to represent the implant in the working cast or printed model.')])],
      note='BioHorizons: "Not intended for use with tissue-level implants."')
    I(f'inst-bh-{k}-tbl','ti-base',f'Laser-Lok Titanium Base Abutment {PL[k]}',[f'{code}TBL'],[dict(sys='sys-bh-internal',plat=plat,**C(L,f'{code}TBL {pl}'))],
      note='TP3TBL has a 3.0 mm platform connection but the margin flares to 3.5 mm.' if k=='30' else None)
    I(f'inst-bh-{k}-ctb','ti-base',f'Chairside Ti-Base {PL[k]} (CEREC)',[f'{code}CTB1',f'{code}CTB2',f'{code}CTB3'],[dict(sys='sys-bh-internal',plat=plat,**C(L,f'{code}CTB1 {code}CTB2 {code}CTB3 {pl}'),extraSrc=[C(L,'BioHorizons Chairside Ti-Bases may be used with the Sirona CAD/CAM System')])],
      note=('Compatible with CEREC size S scanbodies and blocks.' if k=='30' else 'Compatible with CEREC size L scanbodies and blocks.')+' Scan with the matching Chairside Scan Post.')
    I(f'inst-bh-{k}-csp','scan-body',f'Chairside Scan Post {PL[k]} (CEREC)',[f'{code}CSP1',f'{code}CSP2',f'{code}CSP3'],[dict(sys='sys-bh-internal',plat=plat,**C(L,f'{code}CSP1 {code}CSP2 {code}CSP3 {pl}'))])
HD=['135-251','135-351','135-451','134-350','134-450']
I('inst-bh-hexdriver','driver','.050" (1.25 mm) Hex Driver (manual / handpiece)',HD,
  [dict(sys='sys-bh-internal',plat=f'bh-{k}',**C(L,'Fits all implant prosthetic platforms. Low-profile screw head.'),checkArticles=False,
        extraSrc=[C(L,'135-351 Manual Hex Driver'),C(L,'Utilizes the .050” (1.25mm) Hex Driver. Final torque: 30Ncm.')],
        note='The abutment screw PXAS "Fits all implant prosthetic platforms" and "Utilizes the .050” (1.25mm) Hex Driver".') for k in ['30','35','45','57']]+
  [dict(sys='sys-bh-proconical',plat=p,**C(K,'Hand-tighten (10-15Ncm) with the 0.50" (1.25mm) Hex Driver.'),checkArticles=False,ready=False,
        note='The Pro Conical catalog names the .050" (1.25 mm) Hex Driver for its parts but does not list driver article numbers; numbers are from the Internal catalog.') for p in ['bh-pc-n','bh-pc-r']],
  conn='conn-bh-internal')
instruments[-1]['fitsConnectionIds']=['conn-bh-internal','conn-bh-conical']
for p,u,w in [('bh-pc-n','CN','Narrow'),('bh-pc-r','CR','Regular')]:
    I(f'inst-bh-pc-{u.lower()}-ila','analog',f'Conical Implant Lab Analog {w} (printed or cast model)',[f'{u}ILA',f'{u}ILA25'],[dict(sys='sys-bh-proconical',plat=p,**C(K,f'{u}ILA {w} Single unit'),extraSrc=[C(K,'For printed and cast models. Titanium alloy.')])],conn='conn-bh-conical')
    I(f'inst-bh-pc-{u.lower()}-tsb','scan-body',f'Scanbody {w} (Tapered Pro Conical)',[f'{u}TSB'],[dict(sys='sys-bh-proconical',plat=p,**C(K,f'{u}TSB {w}'),extraSrc=[C(K,'For optical, 3-dimensional localization of Tapered Pro Conical Implants')])],conn='conn-bh-conical')
    I(f'inst-bh-pc-{u.lower()}-csp','scan-body',f'Scan Post for CEREC Scanbody {w} (Tapered Pro Conical)',[f'{u}CSP'],[dict(sys='sys-bh-proconical',plat=p,**C(K,f'{u}CSP {w}'))],conn='conn-bh-conical')
    I(f'inst-bh-pc-{u.lower()}-tibase','ti-base',f'Conical Ti Base, Engaging / Non-Engaging {w}',[f'{u}TE0S',f'{u}TE2S',f'{u}TE0T',f'{u}TN0',f'{u}TN2'],
      [dict(sys='sys-bh-proconical',plat=p,**C(K,f'{u}TE0S 0.8mm 4.7mm'))],conn='conn-bh-conical',note='Short (4.7 mm) and tall (6.5 mm) posts; gingival heights 0.8-4.0 mm. Row read in the Narrow/Regular block of the table.')
    I(f'inst-bh-pc-{u.lower()}-tibase-cerec','ti-base',f'Conical Ti Base, Engaging, CEREC Compatible {w}',[f'{u}TE0',f'{u}TE2'],
      [dict(sys='sys-bh-proconical',plat=p,**C(K,f'{u}TE0 0.8mm Ti Base: Camlog - CONELOG {"3.3" if u=="CN" else "3.8"}/0.8'))],conn='conn-bh-conical',
      note='In CEREC software you select the Camlog CONELOG titanium base of the listed size; this is a software selection, not a statement that Camlog parts fit.')
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/70-biohorizons.json','w'),indent=1,ensure_ascii=False)
print(len(instruments))
