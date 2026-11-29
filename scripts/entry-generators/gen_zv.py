import json
CC='src-zv-certain-catalog'; EC='src-zv-exhex-catalog'; EO='src-zv-exhex-ordering'; TC='src-zv-tooling-chart'; DA='src-zv-digital-analogs'; GT='src-zv-gentek-2025'; ELOS='src-elos-overview'
conns=[dict(id='conn-zv-certain',name='ZimVie Certain (6/12 hex)',type='internal-hex',
            claim=dict(src='src-zv-restorative-manual',page=8,section='Certain Internal Connection',quote='The 6/12 hex inside the internal connection incorporates both a 6-point single and a 12-point double hex.')),
       dict(id='conn-zv-exhex',name='ZimVie External Hex',type='external-hex',
            claim=dict(src=EO,page=4,quote='External Hex Implants have a color-coded restorative platform with four different seating surfaces'))]
CP=['34','41','50','60']; CDIAM={'34':['3.25','4 (platform-switched 4/3)'],'41':['4','5 (platform-switched 5/4)'],'50':['5','6 (platform-switched 6/5)'],'60':['6']};
EDIAM={'34':[('3.25',2,'3.25 mmD x 3.4 mmP')],'41':[('3.75',3,'3.75 mmD x 4.1 mmP'),('4.0',2,'4.0 mmD x 4.1 mmP')],'50':[('5.0',2,'5.0 mmD x 5.0 mmP')],'60':[('6.0',2,'6.0 mmD x 6.0 mmP')]}; CL={'34':'3.4 mm','41':'4.1 mm','50':'5.0 mm','60':'6.0 mm'}
systems=[
 dict(id='sys-zv-certain',manufacturer='ZimVie (Biomet 3i)',line='Certain (T3 PRO, T3, Osseotite)',productStatus='current',level='bone-level',connectionId='conn-zv-certain',
   claims=[dict(src=CC,page=4,section=None,quote='Tapered Certain Internal Connection Implants',note='Listed in the current US Certain product catalog.')],
   notes='Platform = restorative platform (seating surface). Platform-switched implants (e.g. 4/3, 5/4, 6/5 mmP) restore on the smaller platform; the implant-diameter-to-platform table in the catalog is not reliably quotable as text, so implant diameters are taken from the catalog p.4 drawings and headers.',
   platforms=[dict(id=f'certain-{p}',label=f'{CL[p]} (Certain)',claim=dict(src=CC,page=30,section='Color-Coding',quote='3.4 mm 4.1 mm 5 mm 6 mm',
       note='Implant diameters from catalog p.4: non-platform-switched 3.25/4/5/6 mmD restore on 3.4/4.1/5/6; platform-switched 4/3, 5/4, 6/5 mmP restore on 3.4, 4.1, 5 (platform printed above each implant drawing).'),
       implantDiameters=[dict(mm=m,src=CC,page=4,quote='Length 4/3 mmP 5/4 mmP 6/5 mmP 3.25 mmD 4 mmD 5 mmD 6 mmD') for m in CDIAM[p]]) for p in CP]),
 dict(id='sys-zv-exhex',manufacturer='ZimVie (Biomet 3i)',line='External Hex (T3, Osseotite)',productStatus='current',level='bone-level',connectionId='conn-zv-exhex',
   claims=[dict(src=EC,page=4,section=None,quote='Tapered and Parallel Walled External Hex Implants',note='Listed in the current External Hex product catalog.')],
   notes='Ordering information: "The hex size of the 4.1 mm, 5.0 mm, and 6.0 mm is the same."',
   platforms=[dict(id=f'exhex-{p}',label=f'{CL[p]} (External Hex)',claim=dict(src=EO,page=4,quote='four different seating surfaces: 3.4 mm, 4.1 mm, 5.0 mm, and 6.0 mm'),implantDiameters=[dict(mm=m,src=EO,page=pg,quote=q) for m,pg,q in EDIAM[p]]) for p in CP]),
]
instruments=[]
def F(sys,plat,src,page,section,quote,**kw):
    d=dict(sys=sys,plat=plat,src=src,page=page,section=section,quote=quote); d.update(kw); return d
def I(iid,kind,name,manu,arts,conns,fits,note=None):
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=manu,articleNumbers=arts,fitsConnectionIds=conns,fits=fits,note=note))
ZV='ZimVie (Biomet 3i)'
# digital analogs
ce={'34':'IMMILA','41':'IILA20','50':'IILAW5','60':'IILAW6'}; eh={'34':'MMILA','41':'ILA20','50':'ILAW5','60':'ILAW6'}
cq={'34':'3.4 MM(D) IMMILA','41':'4.1 MM(D) IILA20','50':'5.0 MM(D) IILAW5','60':'6.0 MM(D) IILAW6'}
eq={'34':'3.4 MM(D) MMILA','41':'4.1 MM (D) ILA20','50':'5.0 MM(D) ILAW5','60':'6.0 MM(D) ILAW6'}
eo={'34':'Lab Analog MMILA','41':'Lab Analog ILA20','50':'Lab Analog ILAW5','60':'Lab Analog ILAW6'}
dual=dict(src=DA,page=1,quote='can now be used in both a stone model or a 3D printed model workflow')
for p in CP:
    I(f'inst-zv-certain-{p}-digital-analog','analog',f'Certain {CL[p]} Digital Analog (stone or 3D printed model)',ZV,[ce[p]],['conn-zv-certain'],
      [F('sys-zv-certain',f'certain-{p}',DA,2,'Certain Internal Connection Digital Analogs',cq[p],extraSrc=[dual])],
      note='Data sheet ZV1903: same part numbers as the earlier analogs, redesigned for 3D printed models. Digital Analog Fixation Screw ZFX15Z-FS is listed separately.')
    I(f'inst-zv-exhex-{p}-digital-analog','analog',f'External Hex {CL[p]} Digital Analog (stone or 3D printed model)',ZV,[eh[p]],['conn-zv-exhex'],
      [F('sys-zv-exhex',f'exhex-{p}',DA,2,'External Hex Connection Digital Analogs',eq[p],extraSrc=[dual,dict(src=EO,page=10,quote=eo[p])])],
      note='Data sheet ZV1903: same part numbers as the earlier analogs, redesigned for 3D printed models.')
# Encode healing abutments, Certain (catalog p30)
enc={'34':(['IEHA343','IEHA344','IEHA346','IEHA348','IEHA353','IEHA354','IEHA356','IEHA358'],['IEEHA343','IEEHA345','IEEHA347','IEEHA353','IEEHA355','IEEHA357'],'3.4 mmD 5 mmP IEHA353','3.4 mmD 5.0 mmP IEEHA353'),
     '41':([f'IEHA4{a}{b}' for a in '456' for b in '3468'],[f'IEEHA4{a}{b}' for a in '4567' for b in '357'],'4.1 mmD 5 mmP IEHA453','4.1 mmD 6.0 mmP IEEHA463'),
     '50':([f'IEHA5{a}{b}' for a in '56' for b in '3468'],[f'IEEHA5{a}{b}' for a in '567' for b in '357'],'6 mmP IEHA563 IEHA564 IEHA566 IEHA568','5.0 mmD 6.0 mmP IEEHA563'),
     '60':(['IEHA663','IEHA664','IEHA666','IEHA668'],['IEEHA663','IEEHA665','IEEHA6683','IEEHA6685','IEEHA673','IEEHA675'],'6 mmD 6.8 mmP IEHA663','6.0 mmD 6.8 mmP IEEHA6683')}
scanuse=dict(src=CC,page=29,quote='Eliminate the healing abutment and impression coping or scan body swapping process')
for p,(a,b,q1,q2) in enc.items():
    I(f'inst-zv-certain-{p}-encode','scan-body',f'BellaTek Encode / Encode Emergence healing abutment, Certain {CL[p]} (scanned as the scan body)',ZV,a+b,['conn-zv-certain'],
      [F('sys-zv-certain',f'certain-{p}',CC,30,'Encode Emergence',q1,extraSrc=[dict(src=CC,page=30,quote=q2),scanuse])],
      note='A healing abutment with occlusal codes that is scanned in place of a scan body. IEHA = Encode, IEEHA = Encode Emergence. Several emergence profiles and heights per platform.')
# Encode, External Hex (ordering p4)
ehe={'34':(['EHA343','EHA344','EHA346','EHA348','EHA353','EHA354','EHA356','EHA358'],'3.8 mmEP x 3.0 mmH EHA343'),
     '41':([f'EHA4{a}{b}' for a in '456' for b in '3468'],'4.1 mmEP x 3.0 mmH EHA443'),
     '50':([f'EHA5{a}{b}' for a in '56' for b in '3468'],'5.6 mmEP x 3.0 mmH EHA553'),
     '60':(['EHA663','EHA664','EHA666','EHA668'],'6.8 mmEP x 3.0 mmH EHA663')}
for p,(a,q) in ehe.items():
    I(f'inst-zv-exhex-{p}-encode','scan-body',f'BellaTek Encode healing abutment, External Hex {CL[p]} (scanned as the scan body)',ZV,a,['conn-zv-exhex'],
      [F('sys-zv-exhex',f'exhex-{p}',EO,4,'Encode® Healing Abutments',q,
         note=f'Quote is the first row of the table printed under the "{CL[p][:-3]} mmP Restorative Platform" heading; the quote itself does not name the platform. Auditor to confirm row grouping on the PDF.',
         extraSrc=[dict(src=EC,page=18,quote='BellaTek Encode Impression System (Available for Certain and External Hex Connections)')])],
      note='A healing abutment with occlusal codes that is scanned in place of a scan body. "Encode Healing Abutments are two pieces."')
# GenTek scan bodies
for p in CP:
    I(f'inst-zv-certain-{p}-gentek-scanbody','scan-body',f'GenTek Scan Body, Certain {CL[p]}',ZV,[f'ZFX05Z-ZB-CE-{p}'],['conn-zv-certain'],
      [F('sys-zv-certain',f'certain-{p}',GT,18,'Certain Restorative Platform Connection',f'{CL[p][:-3]} ZFX05Z-ZB-CE-{p}')],note='Includes screw. Hand-tighten.')
ehsb={'34':'31','41':'41','50':'50','60':'60'}
for p in CP:
    art=f'ZFX-05Z-ZB-EX-{ehsb[p]}'
    if p=='34':  # GUDID (labeler Zfx GmbH) lists -34; the ordering brochure prints -31 (likely misprint; Max said -34)
        I('inst-zv-exhex-34-gentek-scanbody','scan-body','GenTek IOS Scan Body, External Hex 3.4 mm',ZV,['ZFX05Z-ZB-EX-34'],['conn-zv-exhex'],
          [F('sys-zv-exhex','exhex-34','src-gudid-zfx-ex34','section','Device Identifier (DI) Information','GenTek® Scanbody, External Hex, 3.4mmD Version or Model: ZFX05Z-ZB-EX-34',
             extraSrc=[dict(src=EO,page=6,quote='3.4 mm IOS Scan Body ZFX-05Z-ZB-EX-31')],
             note='FDA device database (AccessGUDID) record filed by Zfx GmbH (a ZimVie company) lists model ZFX05Z-ZB-EX-34, in commercial distribution. ZimVie\'s External Hex ordering brochure prints -31 for the same item; no GUDID record exists for -31.')],
          note='Max (2026-11-28) said the number is -34; the FDA device database agrees. The brochure\'s -31 looks like a misprint. "Not available in all markets."')
        continue
    I(f'inst-zv-exhex-{p}-gentek-scanbody','scan-body',f'GenTek IOS Scan Body, External Hex {CL[p]}',ZV,[art],['conn-zv-exhex'],
      [F('sys-zv-exhex',f'exhex-{p}',EO,6,'GenTek Scan Bodies',f'{CL[p]} IOS Scan Body {art}')],
      note='Item number as printed in the External Hex ordering information (the 3.4 mm item ends in -31). Max (2026-11-28) says the correct number is ZFX-05Z-ZB-EX-34; no document found yet that prints -34. The GenTek 2025 catalogue does not list External Hex parts; see CONFLICTS.md. "Not available in all markets."' if p=='34' else 'The GenTek 2025 catalogue does not list External Hex parts; see CONFLICTS.md. "Not available in all markets."')
# GenTek ti-bases, Certain standard post (p12) and ASC (p4)
std={'34':('ZFX11-ZB-CE-3447-ES','ZFX11-ZB-CE-3447-NES'),'41':('ZFX11-ZB-CE-4147-EL','ZFX11-ZB-CE-4147-NEL'),'50':('ZFX11-ZB-CE-5047-EL','ZFX11-ZB-CE-5047-NEL')}
for p,(e,n) in std.items():
    lab=CL[p][:-3]
    I(f'inst-zv-certain-{p}-gentek-tibase','ti-base',f'GenTek Ti-Base with standard post, engaging, Certain {CL[p]}',ZV,[e],['conn-zv-certain'],
      [F('sys-zv-certain',f'certain-{p}',GT,12,'Certain Restorative Platform Connection',f'{lab} {e}')],note='Height 4.7 mm. Sirona inCoris Meso block / CEREC compatible; S or L scan-body/block size per catalog footnote.')
    I(f'inst-zv-certain-{p}-gentek-tibase-ne','ti-base',f'GenTek Ti-Base with standard post, non-engaging, Certain {CL[p]}',ZV,[n],['conn-zv-certain'],
      [F('sys-zv-certain',f'certain-{p}',GT,12,'Certain Restorative Platform Connection',f'{lab} {n}')],note='Multi-unit. Height 4.7 mm.')
asc={'34':(['ZFX11ZB-CE34ASZ03E','ZFX11ZB-CE34AS13E','ZFX11ZB-CE34AS26E'],['ZFX11ZB-CE34ASZ03N','ZFX11ZB-CE34AS13N']),
     '41':(['ZFX11ZB-CE41ASZ03E','ZFX11ZB-CE41AS13E','ZFX11ZB-CE41AS26E'],['ZFX11ZB-CE41ASZ03N','ZFX11ZB-CE41AS13N']),
     '50':(['ZFX11ZB-CE50ASZ03E','ZFX11ZB-CE50AS13E','ZFX11ZB-CE50AS26E'],['ZFX11ZB-CE50ASZ03N','ZFX11ZB-CE50AS13N'])}
ascq={'34':'3.4 1.3 ZFX11ZB-CE34AS13E','41':'4.1 1.3 ZFX11ZB-CE41AS13E','50':'5.0 1.3 ZFX11ZB-CE50AS13E'}
for p,(e,n) in asc.items():
    I(f'inst-zv-certain-{p}-asc-tibase','ti-base',f'GenTek ASC (angulated screw channel) Ti-Base engaging, Certain {CL[p]}',ZV,e,['conn-zv-certain'],
      [F('sys-zv-certain',f'certain-{p}',GT,4,'Certain Restorative Platform Connection',ascq[p],extraSrc=[dict(src=CC,page=33,quote=('7 1.3 ZFX11ZB-CE41AS13E' if p=='41' else f'{CL[p][:-3] if p!="50" else "5"} mmD 1.3 ZFX11ZB-CE{p}AS13E'))])],
      note='Collar heights 0.3, 1.3, 2.6 mm; post height 7 mm. Uses Gold-Tite hexalobular screw.')
    I(f'inst-zv-certain-{p}-asc-tibase-ne','ti-base',f'GenTek ASC Ti-Base non-engaging, Certain {CL[p]}',ZV,n,['conn-zv-certain'],
      [F('sys-zv-certain',f'certain-{p}',GT,4,'ASC Ti-Base Non-Engaging',f'0.3 ZFX11ZB-CE{p}ASZ03N')],
      note='Collar heights 0.3 and 1.3 mm. The Certain catalog p.33 prints ZFX11ZB-CE41AS13E in the 4.1 non-engaging list; see CONFLICTS.md.' if p=='41' else 'Collar heights 0.3 and 1.3 mm.')
# GenTek External Hex ti-bases (ordering p6)
for p in ['34','41','50']:
    a=f'ZFX11-ZB-EX-{p}47-EL'; b=f'ZFX11-ZB-EX-{p}47-NEL'
    I(f'inst-zv-exhex-{p}-gentek-tibase','ti-base',f'GenTek Ti-Base with standard post, External Hex {CL[p]} (engaging / non-engaging)',ZV,[a,b],['conn-zv-exhex'],
      [F('sys-zv-exhex',f'exhex-{p}',EO,6,'GenTek Ti-Bases',f'{CL[p]} {a} {b}')],note='Height 4.7 mm. "Not available in all markets." Not in the GenTek 2025 catalogue; see CONFLICTS.md.')
# drivers
rd='Tooling chart lists this driver for the whole connection, not per platform. Needs Max to confirm per platform.'
fits=[F('sys-zv-certain',f'certain-{p}',TC,1,'Certain® Connection','Torque 20 Ncm | .048/1.20 mm Hex',ready=False,checkArticles=False,note=rd+' Use: healing abutments (incl. Encode), abutments, prosthetic and cover screws.') for p in CP]
fits+=[F('sys-zv-exhex',f'exhex-{p}',TC,2,'External Hex Connection','Square: torque 35 Ncm, Hexed: torque 20 Ncm.',ready=False,checkArticles=False,note=rd+' Use: externally hexed Encode healing abutments and abutment screws. The External Hex chart prints the long latch tip as "IHXL1.2D"; the Certain chart and ordering info print IXL1.2D.') for p in CP]
I('inst-zv-large-hex-driver','driver','Large hex driver .048 in / 1.20 mm (finger drivers and latch/ratchet tips)',ZV,['PHD02N','PHD03N','IHX1.2D','IXL1.2D','RASH3N','RASH8N'],[],fits,
  note='Drives healing abutments (incl. Encode) and abutment screws, not the implant.')
I('inst-zv-gentek-asc-driver','driver','GenTek ASC hexalobular screwdriver (for L-TIRW or TWR)',ZV,['ZFX02HLD21','ZFX02HLD28','ZFX02HLD36','TASCT24','TASCT30','TASCD24','TASCD30'],[],
  [F('sys-zv-certain',f'certain-{p}',GT,7,'Tools for GenTek Angulated Screw Channel Ti-Bases','Compatible with L-TIRW ZFX02HLD28',ready=False,
     note='GenTek catalogue lists these hexalobular screwdrivers for the ASC ti-bases as a group, not per platform. The Certain tooling chart (ZV3222 p.1) shows TASCT24/30 and ZFX02HLD21/28/36 in the GenTek ASC column.',
     extraSrc=[dict(src=TC,page=1,section='Certain® Connection',quote='ZFX02HLD21')]) for p in ['34','41','50']],
  note='Drives the hexalobular retaining screw of GenTek ASC ti-bases. (ASCDT24/30 on the same chart are for BellaTek Flex and Express ti-bases, a different product, and are not listed here.)')
fits=[F('sys-zv-certain',f'certain-{p}',GT,18,'Certain Restorative Platform Connection','Hex Driver, Short, with GemLock Retention 1.25 mmD, 22 mmL HXGR1.25',ready=False,checkArticles=False,
        note='GenTek catalogue lists these hex drivers for the Certain scan bodies as a group, not per platform.') for p in CP]
fits+=[F('sys-zv-exhex',f'exhex-{p}',EO,7,'GemLock Screwdriver','Hex Driver, Long, with GemLock Retention',ready=False,checkArticles=False,
        note='Ordering information lists this GemLock hex driver next to the GenTek External Hex parts, not per platform; only the long driver HXLGR1.25 is listed there.') for p in CP]
I('inst-zv-gentek-sb-driver','driver','GenTek scan-body hex driver .050 in / 1.25 mm (GemLock)',ZV,['HXGR1.25','HXLGR1.25','HX1.25D','HXL1.25D'],[],fits,note='For GenTek scan body screws.')
I('inst-zv-square-driver','driver','Square driver and driver tip (External Hex Gold-Tite square screws)',ZV,['PSQD0N','PSQD1N','RASQ3N','RASQ8N'],[],
  [F('sys-zv-exhex',f'exhex-{p}',TC,2,'External Hex Connection','Square: torque 35 Ncm, Hexed: torque 20 Ncm.',ready=False,note=rd+' For square Gold-Tite abutment screws and square try-in screws.') for p in CP])
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('/home/user/implantmatch/data/entries/30-zimvie.json','w'),indent=1,ensure_ascii=False)
print(len(instruments))
