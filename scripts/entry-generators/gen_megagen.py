# MegaGen entries, Stage 2 group 1. Primary: the current US AnyRidge catalog (its Digital Material pages also list
# RP (3D-printed model) analogs for BlueDiamond and AnyOne). Table columns were checked on the rendered pages 68-69.
import json
AR='src-mg-anyridge-us'; BT='src-mg-bd-tabloid-us'; AO='src-mg-anyone-us'; AX='src-mg-anyone-ext-en'
M='MegaGen'
conns=[
 dict(id='conn-mg-anyridge',name='MegaGen AnyRidge (5° Morse taper with internal hex)',type='conical-hex',
   claim=dict(src=AR,page=9,quote='Connection : 5° Morse taper',extraSrc=[dict(src=AR,page=11,quote='Internal Hex : 2.3mm Platform')],
     note='MegaGen calls it the "Magic Five" connection: 5° Morse taper with a 2.3 mm internal hex, the same in all AnyRidge fixtures.')),
 dict(id='conn-mg-bd',name='MegaGen BlueDiamond X-FIT (30° conical with octagon)',type='octagon',
   claim=dict(src=BT,page=2,quote='First, with 30˚ internal conical arch-type keystone',
     note='The older international catalog describes X-FIT as "a 30° internal conical connection" with an "Arch Keystone Octa Connection". Classed under internal octagon here; it is a conical octagon, not Straumann synOcta.')),
 dict(id='conn-mg-anyone-int',name='MegaGen AnyOne Internal (11° internal hex)',type='internal-hex',
   claim=dict(src=AO,page=4,quote='single prosthetic connection for all fixture sizes with 11° internal hex connection',note='Cited for the 11° internal hex only. Despite "single connection", the catalog\'s own p.7 table gives the Ø3.5 fixture a narrower Ø3.1 connection.')),
 dict(id='conn-mg-anyone-ext',name='MegaGen AnyOne External (external hex)',type='external-hex',
   claim=dict(src=AX,page=3,quote='External Hex type implant',note='From the older international AnyOne External catalog (2019 upload).')),
]
RPQ='Analogs in this table are listed as "RP Analog" for 3D-printed models. Row read on the rendered page.'
systems=[
 dict(id='sys-mg-anyridge',manufacturer=M,line='AnyRidge',productStatus='current',level='bone-level',connectionId='conn-mg-anyridge',
   claims=[dict(src=AR,page=11,quote='(Same in all fixtures)',note='Current US catalog (2026 printing). One connection for all AnyRidge fixture diameters.')],
   platforms=[dict(id='mg-anyridge',label='Single platform for all diameters (AnyRidge)',claim=dict(src=AR,page=11,quote='Internal Hex : 2.3mm Platform Diameter (Same in all fixtures)'),implantDiameters=[])]),
 dict(id='sys-mg-bd',manufacturer=M,line='BlueDiamond (NC / RC)',productStatus='current',level='bone-level',connectionId='conn-mg-bd',
   claims=[dict(src=BT,page=1,quote='A cut above the rest: Masterpiece of Implant Technology BLUEDIAMOND IMPLANT',note='Current US product sheet. No current US BlueDiamond catalog was found; the full catalog is the older international one.')],
   platforms=[dict(id='mg-bd-nc',label='NC (BlueDiamond Ø3.3)',claim=dict(src=AR,page=68,quote='BLUE NC Ø3.3 AROLAN',note=RPQ),implantDiameters=[]),
              dict(id='mg-bd-rc',label='RC (BlueDiamond)',claim=dict(src=AR,page=68,quote='DIAMOND RC Ø4.1 AROLAR',note=RPQ),implantDiameters=[])]),
 dict(id='sys-mg-anyone-int',manufacturer=M,line='AnyOne Internal',productStatus='current',level='bone-level',connectionId='conn-mg-anyone-int',
   claims=[dict(src=AO,page=4,quote='single prosthetic connection for all fixture sizes',note='US AnyOne catalog. Its own fixture table shows the Ø3.5 fixture with a narrower connection (Ø3.1), so Ø3.5 is listed separately.')],
   notes='The Ø3.5 fixture has a narrower connection (Ø3.1) than Ø4.0-8.0 (Ø3.3) and its own analog, despite the catalog calling it a single connection, so it is listed as its own platform (audit 2026-11-29).',
   platforms=[dict(id='mg-anyone-int-35',label='Small: Ø3.5 implant only (AnyOne Internal, connection Ø3.1)',claim=dict(src=AO,page=7,quote='Ø3.5 Ø3.9 Ø3.5 Ø2.6 Ø3.4(0.25) 7.0 / 8.0 / 9.5 / 11.0 / 12.5 / 14.5 Ø3.1',
                  note='Fixture dimension table, last column = connection diameter.',extraSrc=[dict(src=AO,page=16,quote='Magenta analog for Ø3.5 fixture.')]),implantDiameters=[]),
              dict(id='mg-anyone-int',label='Regular & Wide: Ø4.0-8.0 implants (AnyOne Internal, connection Ø3.3)',claim=dict(src=AO,page=7,quote='Ø4.0 Ø4.3 Ø3.9 Ø3.0 Ø3.6(0.35) 7.0 / 8.0 / 9.5 / 11.0 / 12.5 / 14.5 Ø3.3',
                  note='Fixture dimension table, last column = connection diameter; Ø4.5-8.0 rows also end in Ø3.3.',extraSrc=[dict(src=AO,page=16,quote='Blue analog for all fixture sizes for Ø4.0~Ø8.0.')]),implantDiameters=[])]),
 dict(id='sys-mg-anyone-ext',manufacturer=M,line='AnyOne External (S / R / W)',productStatus='current',level='bone-level',connectionId='conn-mg-anyone-ext',
   claims=[dict(src=AR,page=68,quote='S Ø3.5 CEXEAS3509 AnyOne R Ø4.1 9 CEXEAR4109 External W Ø5.0 CEXEAW5009',note='Still listed in the current US AnyRidge catalog (RP analog table).')],
   platforms=[dict(id='mg-anyone-ext-s',label='S (AnyOne External)',claim=dict(src=AR,page=68,quote='S Ø3.5 CEXEAS3509',note=RPQ),implantDiameters=[]),
              dict(id='mg-anyone-ext-r',label='R (AnyOne External)',claim=dict(src=AR,page=68,quote='R Ø4.1 9 CEXEAR4109',note=RPQ),implantDiameters=[]),
              dict(id='mg-anyone-ext-w',label='W (AnyOne External)',claim=dict(src=AR,page=68,quote='W Ø5.0 CEXEAW5009',note=RPQ),implantDiameters=[])]),
]
CN={'sys-mg-anyridge':'conn-mg-anyridge','sys-mg-bd':'conn-mg-bd','sys-mg-anyone-int':'conn-mg-anyone-int','sys-mg-anyone-ext':'conn-mg-anyone-ext'}
instruments=[]
def I(iid,kind,name,arts,fits,note=None):
    fl=[dict(sys=s,plat=p,src=AR,page=pg,section=None,quote=q,**kw) for s,p,pg,q,kw in fits]
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,fitsConnectionIds=sorted({CN[f['sys']] for f in fl}),fits=fl,note=note))
A=('sys-mg-anyridge','mg-anyridge')
I('inst-mg-ar-scanabutment','scan-body','Scan Abutment (AnyRidge, L 9 / 13)',['AANISR4009T','AANISR4013T'],[A+(68,'9 - AANISR4009T',dict(note='Row "AnyRidge Ø4.0" in the Scan Abutment table (rendered page). Supports 3Shape, Exocad, Dental Wings.'))])
I('inst-mg-ar-scanhealing','scan-body','Scan Healing Abutment + Scan Post (AnyRidge)',['ARISH4004T','ARISH4005T','SP4007.MTN','SP5007.MTN','SP6007.MTN','SP7007.MTN'],
  [A+(68,'Abutment Ø4.0 SP4007.MTN 4 5 ARISH4004T ARISH4005T',dict(note='A healing abutment that stays in and is scanned with a Scan Post on top. Profiles Ø4.0-7.0, heights 4/5/7 (ARISH…); Extra type ARNSH….'))],
  note='Scan Post is disposable and sold in packs of 10. Pick the Scan Post that matches the healing abutment diameter.')
I('inst-mg-ar-scanabutment-c','scan-body','Scan Abutment C-type (AnyRidge, for CEREC)',['ARICSS3405T','ARICSS3410T','ARICSS3420T'],
  [A+(68,'Scan Abutmet Diameter Height Size 0.5 ARICSS3405T',dict(note='Catalog: "Scan Post for Sirona Cerec users" and "In in Lab CAD Software, compatible with Xive Library". Row read on the rendered page.'))])
I('inst-mg-ar-rpanalog','analog','RP Analog (AnyRidge, 3D-printed model)',['CANIAR4009'],[A+(68,'AnyRidge Ø4.0 9 CANIAR4009',{})])
I('inst-mg-ar-zrgen','ti-base','ZrGEN Abutment (titanium base), Hex / Non-Hex (AnyRidge)',['AANIPR4016T','AANIPR4018T','AANIPR4016NT','AANIPR4018NT'],
  [A+(69,'0.6 6 AANIPR4016.MTN AANIPR4016T',dict(note='ZrGEN is MegaGen\'s titanium base ("ZrGEN is the brand name of MegaGen Titanium Base", p.67). Standard Ø4.0 and Ø4.5, several cuff and post heights; Extra type ARZX… also listed.'))])
I('inst-mg-ar-handdriver','driver','Hand Driver 1.2 Hex (AnyRidge abutment screws)',['TCMHDU1200','TCMHDS1200','TCMHDL1200','TCMHDE1200'],
  [A+(55,'Used for all Cover Screws, all Abutment Screws',dict(note='Listed in the AnyRidge catalog; four lengths.'))])
I('inst-mg-bd-rpanalog-nc','analog','RP Analog NC (BlueDiamond, 3D-printed model)',['AROLAN'],[('sys-mg-bd','mg-bd-nc',68,'BLUE NC Ø3.3 AROLAN',{})])
I('inst-mg-bd-rpanalog-rc','analog','RP Analog RC (BlueDiamond, 3D-printed model)',['AROLAR'],[('sys-mg-bd','mg-bd-rc',68,'DIAMOND RC Ø4.1 AROLAR',{})])
I('inst-mg-aoi-rpanalog-35','analog','RP Analog Ø3.5 (AnyOne Internal, 3D-printed model)',['CAOIAS3509'],[('sys-mg-anyone-int','mg-anyone-int-35',68,'AnyOne Only Ø3.5 CAOIAS3509',dict(note='Row "AnyOne Internal, Only Ø3.5" in the RP analog table.'))])
I('inst-mg-aoi-rpanalog','analog','RP Analog Ø4.0+ (AnyOne Internal, 3D-printed model)',['CAOIAR4009'],[('sys-mg-anyone-int','mg-anyone-int',68,'Ø4.0 9 Internal - CAOIAR4009',dict(note='Row "AnyOne Internal Ø4.0" in the RP analog table (rendered page); the Ø3.5 implant uses CAOIAS3509.'))])
for p,a,q in [('s','CEXEAS3509','S Ø3.5 CEXEAS3509'),('r','CEXEAR4109','R Ø4.1 9 CEXEAR4109'),('w','CEXEAW5009','W Ø5.0 CEXEAW5009')]:
    I(f'inst-mg-aoe-{p}-rpanalog','analog',f'RP Analog {p.upper()} (AnyOne External, 3D-printed model)',[a],[('sys-mg-anyone-ext',f'mg-anyone-ext-{p}',68,q,{})])
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/60-megagen.json','w'),indent=1,ensure_ascii=False)
print(len(instruments))
