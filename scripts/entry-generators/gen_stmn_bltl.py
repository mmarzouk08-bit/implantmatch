# Straumann Bone Level (BL/BLT) and Tissue Level (NNC, RN/WN) entries, Stage 2 group 1.
# Primary: 702087 (2026) product reference list p42-50 (columns SC NC RC NNC RN WN, checked on the rendered page).
# Cross-check: 452.200 (2022/23) article index rows, which name the platform in the row itself.
import json
V='src-stmn-702087'; G='src-stmn-702084'; C='src-stmn-catalog-2223'; IFU='src-stmn-variobase-ifu-intl'
MSU='src-stmn-metal-scanbody-us'; MSI='src-stmn-metal-scanbody-int'
COLS='Column read from the table header (SC NC RC NNC RN WN) on the rendered PDF page.'
conns=[
 dict(id='conn-stmn-crossfit',name='Straumann CrossFit®',type='conical',
   claim=dict(src=G,page=9,section='1.3.3 Straumann® Bone Level CrossFit® connection',
     quote='the mechanically locking friction fit of the 15° conical-cylindrical CrossFit® connection with four internal grooves',
     extraSrc=[dict(src=G,page=6,quote='it was possible to incorporate an internal CrossFit® connection')],
     note='Bone Level (SC/NC/RC) and the Tissue Level Narrow Neck CrossFit (NNC) implant use CrossFit connections, but each platform has its own parts (labels SC, NC, RC, NNC). Four internal grooves, not a hex. Icon is an original schematic.')),
 dict(id='conn-stmn-synocta',name='Straumann synOcta®',type='octagon',
   claim=dict(src=G,page=8,section='1.3.1 Straumann® synOcta® Morse taper connection',
     quote='with an 8° cone and an octagon for the repositioning of prosthetic parts',
     note='Straumann calls synOcta a Morse taper connection with an 8° cone and an internal octagon. Used by Tissue Level Standard and Standard Plus implants with RN or WN shoulders.')),
]
def plat(pid,label,q,diams=(),**kw):
    return dict(id=pid,label=label,claim=dict(src=IFU,page='section',section='9. Compatibility information',quote=q,**kw),implantDiameters=list(diams))
systems=[
 dict(id='sys-stmn-bl',manufacturer='Straumann',line='Bone Level (BL) and Bone Level Tapered (BLT)',productStatus='current',level='bone-level',connectionId='conn-stmn-crossfit',
   claims=[dict(src=G,page=7,section='Straumann® Bone Level Implant – Straumann expertise applied at',quote='Implant uses a conical-cylindrical connection, the CrossFit® connection',
             note='2026 Straumann surgical basic information (basis for productStatus = current).'),
           dict(src=G,page=4,quote='For information on the Straumann® Bone Level Tapered Implant, please refer to the brochure',
             extraSrc=[dict(src=C,page=7,quote='Bone Level Tapered Implants SC NC RC RC')],
             note='BLT is referred to in the 2026 document; its SC/NC/RC platforms are listed in the older 2022/23 catalog.')],
   notes='SC (Small CrossFit) exists only on the 2.9 mm BLT implant. BL and BLT share the NC and RC parts.',
   platforms=[
     plat('sc','SC (Small CrossFit, BLT 2.9 mm only)','SC (Small CrossFit®) Parts labeled SC',
          [dict(mm='2.9',src=C,page=2,quote='SC Small CrossFit® = implant diameter 2.9 mm, BLT implants')]),
     plat('nc','NC (Narrow CrossFit)','NC (Narrow CrossFit®) Parts labeled NC',
          [dict(mm='3.3',src=G,page=9,quote='NC: Narrow CrossFit® ∅ 3.3 mm')]),
     plat('rc','RC (Regular CrossFit)','RC (Regular CrossFit®) Parts labeled RC',
          [dict(mm=m,src=G,page=9,quote='Straumann® Bone Level ∅ 4.1 mm and ∅ 4.8 mm Implants have the same connection, the Regular CrossFit® connection (RC)') for m in ('4.1','4.8')]),
   ]),
 dict(id='sys-stmn-tl-nnc',manufacturer='Straumann',line='Tissue Level Standard Plus NNC (Narrow Neck CrossFit)',productStatus='current',level='tissue-level',connectionId='conn-stmn-crossfit',
   claims=[dict(src=G,page=6,section='Standard Plus Narrow Neck CrossFit® Implant',quote='Narrow Neck CrossFit® Implants use the Narrow Neck CrossFit® (NNC) prosthetic components.',
             note='2026 Straumann surgical basic information (basis for productStatus = current).')],
   notes='A tissue-level implant with a CrossFit connection. NNC parts are labeled NNC and are not the same as Bone Level NC parts.',
   platforms=[plat('nnc','NNC (Narrow Neck CrossFit, shoulder Ø 3.5 mm)','NNC (Narrow Neck CrossFit®) Parts labeled NNC',
          [dict(mm='3.3',src=G,page=8,quote='The Narrow Neck CrossFit® (NNC) Implant is a 3.3 mm diameter implant with a narrow prosthetic platform.')])]),
 dict(id='sys-stmn-tl',manufacturer='Straumann',line='Tissue Level Standard and Standard Plus (RN, WN)',productStatus='current',level='tissue-level',connectionId='conn-stmn-synocta',
   claims=[dict(src=G,page=8,section='1.3.1 Straumann® synOcta® Morse taper connection',quote='available for all Straumann® Standard and Standard Plus, Implants with the Regular Neck (RN) and Wide Neck (WN) platform',
             note='2026 Straumann surgical basic information (basis for productStatus = current).')],
   notes='The platform is the implant shoulder (RN 4.8 mm, WN 6.5 mm), not the implant body diameter. The older catalog also lists Tapered Effect (TE) implants on RN/WN.',
   platforms=[
     plat('rn','RN (Regular Neck, shoulder Ø 4.8 mm)','RN (Regular Neck, synOcta®) Parts labeled RN',
          extraSrc=[dict(src=G,page=9,quote='RN: Regular Neck ∅ 4.8 mm'),dict(src=C,page=2,quote='RN Regular Neck = implant shoulder diameter 4.8 mm, S/SP/TE implants')]),
     plat('wn','WN (Wide Neck, shoulder Ø 6.5 mm)','WN (Wide Neck, synOcta®) Parts labeled WN',
          extraSrc=[dict(src=G,page=9,quote='WN: Wide Neck ∅ 6.5 mm'),dict(src=C,page=2,quote='WN Wide Neck = implant shoulder diameter 6.5 mm, S/SP/TE implants')]),
   ]),
]
SYS={'sc':'sys-stmn-bl','nc':'sys-stmn-bl','rc':'sys-stmn-bl','nnc':'sys-stmn-tl-nnc','rn':'sys-stmn-tl','wn':'sys-stmn-tl'}
CONN={'sc':'conn-stmn-crossfit','nc':'conn-stmn-crossfit','rc':'conn-stmn-crossfit','nnc':'conn-stmn-crossfit','rn':'conn-stmn-synocta','wn':'conn-stmn-synocta'}
U={'sc':'SC','nc':'NC','rc':'RC','nnc':'NNC','rn':'RN','wn':'WN'}
instruments=[]
def add(fam,kind,name,p,arts,page,section,quote,x=(),note=None,fitnote=COLS):
    f=dict(sys=SYS[p],plat=p,src=V,page=page,section=section,quote=quote,note=fitnote)
    if x: f['extraSrc']=[dict(src=s,page=pg,quote=q) for s,pg,q in x]
    instruments.append(dict(id=f'inst-stmn-{p}-{fam}',kind=kind,name=f'{U[p]} {name}',manufacturer='Straumann',articleNumbers=arts,fitsConnectionIds=[CONN[p]],fits=[f],note=note))
S42='4.1.1 Implant Level'
# analogs
an={'sc':('025.0023',247,'025.0023 SC Implant Analog, L 11mm, TAN'),'nc':('025.2101',248,'025.2101 NC Bone Level Implant Analog, L 11mm, TAN'),
    'rc':('025.4101',249,'025.4101 RC Bone Level Implant Analog, L 11mm, TAN'),'nnc':('048.127',258,'048.127 NNC Implant analog, L 12.5mm, Ti'),
    'rn':('048.124',258,'048.124 Analog for RN synOcta®, L 12mm, grey w. red stripe, stainless steel'),'wn':('048.171',258,'048.171 WN synOcta® Analog, L 12mm, stainless steel')}
for p,(a,pg,q) in an.items():
    add('analog','analog','Implant Analog',p,[a],42,S42,'Analogs 025.0023 025.2101 025.4101 048.127 048.124 048.171',[(C,pg,q)])
ra={'sc':('025.0024',247,'025.0024 SC Repositionable Implant Analog, L 17mm, stainless steel',108,'SC Repositionable Implant'),
    'nc':('025.2102',248,'025.2102 Repositionable Implant Analog NC',112,'for fully digital and conventional workflow'),
    'rc':('025.4102',249,'025.4102 Repositionable Implant Analog RC',138,'for fully digital and conventional workflow'),
    'rn':('048.129',258,'048.129 Repositionable Implant Analog RN',70,'for fully digital and conventional workflow'),
    'wn':('048.172',258,'048.172 Repositionable Implant Analog WN',88,'for fully digital and conventional workflow')}
for p,(a,pg,q,pg2,q2) in ra.items():
    add('repo-analog','analog','Repositionable Implant Analog (printed or stone model)',p,[a],42,S42,'Repositionable Implant Analogs – 025.0024 025.2102 025.4102 048.129 048.172',[(C,pg,q),(C,pg2,q2)],
        note='Straumann: "for fully digital and conventional workflow". No NNC version is listed.')
sb={'sc':('025.0077','SC 025.0077 ∅3.7','SC 025.0077 ∅ 3.7'),'nc':('025.0078','NC 025.0078 ∅4.0 13 mm','NC 025.0078 ∅ 4.0 13 mm'),
    'rc':('025.0079','RC 025.0079 ∅4.5','RC 025.0079 ∅ 4.5'),'nnc':('048.383','NNC 048.383 ∅3.7','NNC 048.383 ∅ 3.7'),
    'rn':('048.384','RN 048.384 ∅5.0 11 mm','Tissue Level RN 048.384 ∅ 5.0 11 mm'),'wn':('048.385','WN 048.385 ∅5.5','WN 048.385 ∅ 5.5')}
for p,(a,qu,qi) in sb.items():
    add('scanbody','scan-body','Metal Scanbody',p,[a],42,S42,'Scanbodies 025.0077 025.0078 025.0079 048.383 048.384 048.385',[(MSU,8,qu),(MSI,8,qi)],
        note='Straumann Metal Scanbody (implant level).')
vc={'sc':(['022.0038','022.0039','022.0040'],[(C,243,'022.0038 SC Variobase® Abutment, with screw, oval, GH 1mm, TAN')]),
    'nc':(['025.2921','022.0102','022.0104','022.0027','022.0106','022.0108'],[(C,249,'025.2921 NC Variobase® Abutment, with screw, D 3.8mm, H 3.5mm, TAN'),(C,243,'022.0027 NC Variobase®, for crown, with screw, Ø 3.8mm, H 5.5mm, TAN')]),
    'rc':(['025.4921','022.0103','022.0105','022.0026','022.0107','022.0109'],[(C,249,'025.4921 RC Variobase® Abutment, with screw, D 4.5mm, H 3.5mm, TAN'),(C,243,'022.0026 RC Variobase®, for crown, with screw, Ø 4.5mm, H 5.5mm, TAN')]),
    'nnc':(['048.709','022.0021'],[(C,261,'048.709 NNC Variobase® Abutment, with screw, D 3.9mm, H 3.75mm, TAN'),(C,243,'022.0021 NNC Variobase®, for crown, with screw, Ø 3.9mm, H 5.75mm, TAN')]),
    'rn':(['048.710','022.0022'],[(C,261,'048.710 RN Variobase® Abutment, with screw, D 5.05mm, H 4mm, TAN'),(C,243,'022.0022 RN Variobase®, for crown, with screw, Ø 5.05mm, H 6mm, TAN')]),
    'wn':(['048.711','022.0023'],[(C,261,'048.711 WN Variobase® Abutment, with screw, D 7mm, H 4.5mm, TAN'),(C,243,'022.0023 WN Variobase®, for crown, with screw, Ø 7mm, H 6.5mm, TAN')])}
for p,(arts,x) in vc.items():
    add('vb-crown','ti-base','Variobase® for Crown',p,arts,42,S42,'022.0038 025.2921 025.4921 048.709 048.710 048.711',x,
        note='Several abutment and gingiva heights; all article numbers listed are in the 2026 table on p.42.')
vas={'nc':['022.0084','022.0093'],'rc':['022.0087','022.0096'],'nnc':['048.876','048.879'],'rn':['048.877','048.880'],'wn':['048.878','048.881']}
vasx={'nc':(243,'022.0084 NC Variobase® for Crown AS, incl. screw, Ø 4.1mm, AH 3.5mm, GH 1mm, TAN'),'rc':(243,'022.0087 RC Variobase® for Crown AS, incl. screw, Ø 4.7mm, AH 3.5mm, GH 1mm, TAN'),
      'nnc':(262,'048.876 NNC Variobase® for Crown AS, incl. screw, Ø 4.2mm, AH 3.8mm, TAN'),'rn':(262,'048.877 RN Variobase® for Crown AS, incl. screw, Ø 5.1mm, AH 4mm, TAN'),
      'wn':(262,'048.878 WN Variobase® for Crown AS, incl. screw, Ø 7mm, AH 4.5mm, TAN')}
for p,arts in vas.items():
    add('vb-crownas','ti-base','Variobase® for Crown AS (angled screw channel)',p,arts,44,None,'022.0084 022.0087 048.876 048.877 048.878',[(C,)+vasx[p]],
        note='Angled screw channel; uses the AS screwdriver, not the SCS screwdriver.')
vbc={'nc':('022.0110','022.0110 NC Variobase® for Bridge/Bar Cylindrical, incl. screw, Ø 4.5mm, AH 3.5mm, TAN',243),'rc':('022.0111','022.0111 RC Variobase® for Bridge/Bar Cylindrical, incl. screw, Ø 4.5mm, AH 3.5mm, TAN',243),
     'nnc':('048.377','048.377 NNC Variobase® for Bridge/Bar Cylindrical, incl. screw, Ø 4.2mm, AH 3.5mm, TAN',259),'rn':('048.378','048.378 RN Variobase® for Bridge/Bar Cylindrical, incl. screw, Ø 5mm, AH 3.5mm, TAN',259),
     'wn':('048.379','048.379 WN Variobase® for Bridge/Bar Cylindrical, incl. screw, Ø 7mm, AH 3.5mm, TAN',259)}
for p,(a,q,pg) in vbc.items():
    add('vb-bridge-cyl','ti-base','Variobase® for Bridge/Bar Cylindrical',p,[a],46,None,'022.0110 022.0111 048.377 048.378 048.379',[(C,pg,q)])
for p,a in zip(['nc','rc','nnc','rn','wn'],['022.0000','022.0001','022.0002','022.0003','022.0004']):
    add('vb-bridge','ti-base','Variobase® for Bridge/Bar',p,[a],46,None,'022.0000 022.0001 022.0002 022.0003 022.0004',
        note='Only the 2026 table lists this item; the older catalog has no row for it to cross-check.')
vcc={'nc':('022.0043','022.0043 NC Straumann® Variobase® C, GH 1 mm, TAN'),'rc':('022.0044','022.0044 RC Straumann® Variobase® C, GH 1 mm, TAN'),
     'nnc':('022.0018','022.0018 NNC Straumann® Variobase® C, TAN'),'rn':('022.0019','022.0019 RN Straumann® Variobase® C, TAN, TAN'),'wn':('022.0020','022.0020 WN Straumann® Variobase® C, TAN, TAN')}
for p,(a,q) in vcc.items():
    add('vbc','ti-base','Variobase® C (for Dentsply Sirona/CEREC)',p,[a],47,None,'022.0043 022.0044 022.0018 022.0019 022.0020',[(C,243,q)],
        note='For Dentsply Sirona CEREC blocks; scanned with the Sirona ScanPost (order via Sirona).')
out=dict(connections=conns,systems=systems,instruments=instruments)
json.dump(out,open('data/entries/11-straumann-bl-tl.json','w'),indent=1,ensure_ascii=False)
print(len(instruments),'instruments')
