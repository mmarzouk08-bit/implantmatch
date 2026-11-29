# Implant Direct entries, Stage 2 group 2. Primary: the 2023 US catalogs Max provided: Legacy LIT-0041 Rev 18
# (src-g2-id-legacy), InterActive LIT-0070 Rev 17 (src-g2-id-interactive), Simply Iconic LIT-0053 Rev 03
# (src-g2-id-simplyiconic). The catalogs state no compatibility with other brands, and none is taken from them.
# The 2016 IFU (src-g2-id-05) compatibility sentences are entered only as system claims, ready:false (Max approved
# using them, via the coordinator); no cross-brand instrument fits are made from them.
# Legacy p.18 (scan adapter / SMARTbase tables) was read on the rendered page.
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
L='src-g2-id-legacy'; IA='src-g2-id-interactive'; SI='src-g2-id-simplyiconic'; IFU='src-g2-id-05'; M='Implant Direct'
OLD='Implant Direct, 2016: '
OLDN=' This is a 2016 IFU (regulator-hosted copy); the claim is old and must be re-checked before go-live. The 2023 catalogs do not repeat it. No part-level fits are made from it.'
conns=[
 dict(id='conn-id-legacy',name='Implant Direct Legacy (internal hex)',type='internal-hex',
   claim=C(L,'Legacy implants feature an industry-standard internal hex connection',2,
     note='Four platforms 3.0 / 3.5 / 4.5 / 5.7 mm. "Industry-standard" is the catalog\'s wording; it names no other brand, so no cross-brand compatibility is recorded from it.')),
 dict(id='conn-id-interactive',name='Implant Direct InterActive / Simply Iconic (12° conical with hex)',type='conical-hex',
   claim=C(IA,'12° conical',4,extraSrc=[C(SI,'conical hex',3),C(SI,'platforms, 3.0mm and 3.4mm, as Implant Direct’s InterActive implant.',9)],
     note='InterActive catalog: "12° conical implant connection", two platforms 3.0 and 3.4 mm. The Simply Iconic catalog calls it a "conical hex connection" with the same two platforms as InterActive.')),
]
def D(src,mm,q,pg): return dict(mm=mm,**C(src,q,pg))
LP={'30':('3.0',14,[('3.2','3.2mmD 3.0mmD SBM 873208')]),
    '35':('3.5',15,[('3.7','3.7mmD 3.5mmD SBM 873708'),('4.2','4.2mmD 3.5mmD SBM 874208')]),
    '45':('4.5',16,[('4.7','4.7mmD 4.5mmD SBM 874708'),('5.2','5.2mmD 4.5mmD SBM 875208')]),
    '57':('5.7',17,[('5.7','5.7mmD 5.7mmD SBM 875708'),('7.0','7.0mmD 5.7mmD SBM 877008')])}
IP={'30':[('3.2','3.2mmD 3.0mmD SBM 653208'),('3.7','3.7mmD 3.0mmD SBM 653708')],'34':[('4.3','4.3mmD 3.4mmD SBM 654308'),('5.0','5.0mmD 3.4mmD SBM 655008')]}
SP={'30':[('3.2','3.2mmD 3.0mmD - 673208NP'),('3.7','3.7mmD 3.0mmD 673706NP'),('4.2','4.2mmD 3.0mmD 674206NP'),('4.7','4.7mmD 3.0mmD 674706NP')],
    '34':[('4.7','4.7mmD 3.4mmD 674706RP'),('5.2','5.2mmD 3.4mmD 675206RP'),('5.7','5.7mmD 3.4mmD 675706RP')]}
systems=[
 dict(id='sys-id-legacy',manufacturer=M,line='Legacy (Legacy1-4, simplyLegacy)',productStatus='current',level='bone-level',connectionId='conn-id-legacy',
   claims=[C(L,'Legacy implants feature an industry-standard internal hex connection',2,note='Legacy catalog LIT-0041 Rev 18 (©2023), provided by Max.'),
           C(IFU,'Legacy System: Surgically and prosthetically compatible with Zimmer Dental Tapered Screw-Vent system.',2,rel='manufacturer-claimed',ready=False,
             note=OLD+'Implant Direct states Legacy is surgically and prosthetically compatible with Zimmer Dental Tapered Screw-Vent.'+OLDN),
           C(IFU,'Also prosthetically compatible with BioHorizons and MIS implants.',2,ready=False,
             note=OLD+'Implant Direct states Legacy is prosthetically compatible with BioHorizons and MIS implants; it does not say which BioHorizons / MIS lines or platforms.'+OLDN)],
   notes='Platform by implant diameter (Legacy4 table, same in the other Legacy lines): 3.0 mm platform = Ø3.2; 3.5 = Ø3.7/4.2; 4.5 = Ø4.7/5.2; 5.7 = Ø5.7/7.0. Legacy1 has no Ø3.2 or Ø7.0. Catalog is from 2023, the newest Max could get.',
   platforms=[dict(id=f'id-legacy-{k}',label=f'{v[0]} mm platform (Legacy)',
       claim=C(L,f'{v[0]}mmD Platform Fixture-Mount',v[1],note='Legacy Selection Chart for this platform.'),
       implantDiameters=[D(L,mm,q,3) for mm,q in v[2]]) for k,v in LP.items()]),
 dict(id='sys-id-interactive',manufacturer=M,line='InterActive (InterActive, simplyInterActive)',productStatus='current',level='bone-level',connectionId='conn-id-interactive',
   claims=[C(IA,'implant connection and a balanced family of four implant diameters and two',4,note='InterActive catalog LIT-0070 Rev 17 (©2023), provided by Max.'),
           C(IFU,'Nobel Biocare conical connection NobelActive™ NP (Narrow Platform – 3.0mm diameter) and NobelActive™ RP (Regular',2,ready=False,
             extraSrc=[C(IFU,'InterActive implants are prosthetically compatible with InterActive 3.0 and 3.4mm abutments and',2),C(IFU,'Platform – 3.4mm diameter) titanium abutments.',2)],
             note=OLD+'Implant Direct states InterActive implants are prosthetically compatible with Nobel Biocare NobelActive NP (3.0) and RP (3.4) titanium abutments, and that InterActive 3.0/3.4 abutments fit NobelActive NP/RP.'+OLDN)],
   notes='3.0 mm platform = Ø3.2/3.7 implants; 3.4 mm platform = Ø4.3/5.0. Catalog is from 2023.',
   platforms=[dict(id=f'id-ia-{k}',label=f'{k[0]}.{k[1]} mm platform (InterActive)',claim=C(IA,v[0][1],6,note='Implant table: diameter, platform.'),
       implantDiameters=[D(IA,mm,q,6) for mm,q in v]) for k,v in IP.items()]),
 dict(id='sys-id-simplyiconic',manufacturer=M,line='Simply Iconic',productStatus='current',level='bone-level',connectionId='conn-id-interactive',
   claims=[C(SI,'platforms, 3.0mm and 3.4mm, as Implant Direct’s InterActive implant.',9,note='Simply Iconic catalog LIT-0053 Rev 03 (©2023), provided by Max. Same two conical platforms as InterActive (Implant Direct\'s own statement).')],
   notes='3.0 mm platform = Ø3.2/3.7/4.2 and Ø4.7 NP; 3.4 mm platform = Ø4.7 RP and Ø5.2/5.7. Ø4.7 exists on both platforms (NP / RP), so check the implant label. The Simply Iconic catalog lists no SMARTbase; InterActive SMARTbase is not entered for Simply Iconic because its own catalog does not list it.',
   platforms=[dict(id=f'id-si-{k}',label=f'{k[0]}.{k[1]} mm platform (Simply Iconic)',claim=C(SI,v[0][1],5,note='Implant table: diameter, platform.'),
       implantDiameters=[D(SI,mm,q,5) for mm,q in v]) for k,v in SP.items()]),
]
CN={'sys-id-legacy':'conn-id-legacy','sys-id-interactive':'conn-id-interactive','sys-id-simplyiconic':'conn-id-interactive'}
instruments=[]
def F(sys,plat,src,q,pg,**kw): return dict(sys=sys,plat=plat,section=None,**C(src,q,pg,**kw))
def I(iid,kind,name,arts,fits,note=None):
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,fitsConnectionIds=sorted({CN[f['sys']] for f in fits}),fits=fits,note=note))
TRI='Its Tri-Grip fixation screw is listed beside the Off-Axis drivers (HT1.3SB / HT1.3B / HT1.3LB / HD1.3B); the catalog does not say which driver the Tri-Grip screw takes.'
# Legacy
LS={'30':('8730-09PT 3.0mmD - 1000-20B',['8730-81','8730-82'],'8730-81 3.0mmD 1.0mm 3.8mmD 1000-20B','8530-06D'),
    '35':('8735-09PT 3.5mmD - 1000-01B',['8735-80N','8735-81','8735-82'],'8735-80N 3.5mmD 0.25mm 3.8mmD 1000-24B','8035-06D'),
    '45':('8745-09PT 4.5mmD - 1000-01B',['8745-80N','8745-82','8745-82W'],'8745-80N 4.5mmD 0.25mm 4.7mmD 1000-24B','8045-06D'),
    '57':('8757-09PT 5.7mmD - 1000-01B',['8757-80N','8757-82'],'8757-80N 5.7mmD 0.25mm 5.7mmD 1000-24B','8057-06D')}
for k,(sq,sb,sbq,an) in LS.items():
    pl=LP[k][0]; plat=f'id-legacy-{k}'
    I(f'inst-id-legacy-{k}-scanadapter','scan-body',f'PEEK/Titanium Scan Adapter {pl} mm (Legacy)',[sq.split()[0]],
      [F('sys-id-legacy',plat,L,sq,18,extraSrc=[C(L,'PEEK/Titanium Scan Adapters Single-Use',18)],note='Row read on the rendered page. For the Implant Direct design library; single-use (multi-use in the lab only).')],note=TRI.replace('Its','The'))
    I(f'inst-id-legacy-{k}-smartbase','ti-base',f'Engaging SMARTbase {pl} mm (Legacy)',sb,
      [F('sys-id-legacy',plat,L,sbq,18,extraSrc=[C(L,'Engaging SMARTbase',18)],note='Rows for this platform read on the rendered page. Titanium base with coping and fixation screw, for digital and conventional use.')],note=TRI)
    I(f'inst-id-legacy-{k}-analog','analog',f'Implant Analog {pl} mm (Legacy, printed and stone models)',[an],
      [F('sys-id-legacy',plat,L,f'{an} {pl}mmD',13,extraSrc=[C(L,'Implant Analogs For printed & stone models',13)])])
# InterActive and Simply Iconic share these part codes (both catalogs list them)
IS={'30':('6530-09PT 3.0mmD 1000-34B','6530-06D',['6530-81N','6530-82N','6530-81','6530-82'],'6530-81N 3.0mmD 1.0mm 3.8mmD 1000-34B'),
    '34':('6534-09PT 3.4mmD 1000-32B','6534-06D',['6534-81XN','6534-82XN','6534-81N','6534-82N','6534-82','6534-82W'],'6534-81XN 3.4mmD 1.0mm 4.4mmD 1000-32B')}
for k,(sq,an,sb,sbq) in IS.items():
    pl=f'{k[0]}.{k[1]}'; ps=[('sys-id-interactive',f'id-ia-{k}',IA),('sys-id-simplyiconic',f'id-si-{k}',SI)]
    I(f'inst-id-ia-{k}-scanadapter','scan-body',f'PEEK/Titanium Scan Adapter {pl} mm (InterActive / Simply Iconic)',[sq.split()[0]],
      [F(s,p,src,sq,14,note='Listed in this line\'s own catalog. For the Implant Direct design library; single-use (multi-use in the lab only).',
         **({'extraSrc':[C(SI,f'Simply Iconic™ {pl} {"1000-34" if k=="30" else "1000-32"} {an} {sq.split()[0]}',12)]} if src==SI else {})) for s,p,src in ps],note='Fixation screw is a Tri-Grip screw (1000-34B / 1000-32B).')
    I(f'inst-id-ia-{k}-analog','analog',f'Implant Analog {pl} mm (InterActive / Simply Iconic, 3D printed and stone models)',[an],
      [F(s,p,src,f'{an} {pl}mmD',14,extraSrc=[C(src,'Implant Analogs 3D Printed & Stone Models',14)]) for s,p,src in ps])
    I(f'inst-id-ia-{k}-smartbase','ti-base',f'Engaging SMARTbase {pl} mm (InterActive)',sb,
      [F('sys-id-interactive',f'id-ia-{k}',IA,sbq,17,extraSrc=[C(IA,'Engaging SMARTbase',17)],note='Rows for this platform. Titanium base with coping and fixation screw, for digital and conventional use.')],
      note=TRI+' Not listed in the Simply Iconic catalog, so not entered for Simply Iconic.')
DQ='HT1.25 1.25mmD Straight Hex Tool Long (For use with Torque Wrench)'
fits=[F('sys-id-legacy',f'id-legacy-{k}',L,DQ,27,extraSrc=[C(L,'Replacement Fixation Screws Requires 1.25mmD Hex',13)]) for k in LP]
fits+=[F('sys-id-interactive',f'id-ia-{k}',IA,DQ,38) for k in IP]+[F('sys-id-simplyiconic',f'id-si-{k}',SI,DQ,37) for k in SP]
I('inst-id-hextool125','driver','1.25 mm Hex Tool (straight, for torque wrench) / 1.25 mm Hex Latch Driver',['HT1.25','HT1.25S','HD1.25'],fits,
  note='All three catalogs list fixation screws, healing collars and transfers as requiring the 1.25 mm hex tool. Also listed: HT1.25L (extra long, InterActive / Simply Iconic) and tapered THT1.25 / THT1.25S. '+TRI.replace('Its Tri-Grip','The SMARTbase / scan adapter Tri-Grip'))
# Cross-brand fits from the 2016 IFU (Max 2026-11-29: use them, labeled "Implant Direct, 2016", re-check before go-live).
# The IFU names abutments only, so only the SMARTbase (an abutment) is fitted; the scan adapter and analog are not.
XQ='InterActive 3.0 and 3.4mm abutments are prosthetically compatible with Nobel Biocare conical connection'
for k,plat in [('30','active-np'),('34','active-rp')]:
    inst=next(i for i in instruments if i['id']==f'inst-id-ia-{k}-smartbase')
    inst['fits'].append(dict(sys='sys-nobel-active',plat=plat,section=None,**C(IFU,XQ,2,rel='third-party',ready=False,checkArticles=False,
        extraSrc=[C(IFU,'NobelActive™ NP (Narrow Platform– 3.0mm diameter) and NobelActive™ RP (Regular Platform – 3.4mm diameter)',2)],
        note=f'Implant Direct, 2016: Implant Direct (not Nobel Biocare) states its InterActive {k[0]}.{k[1]} mm abutments fit NobelActive {"NP" if k=="30" else "RP"} implants. The IFU gives Ø3.5-5.0 for NP and RP together, not per platform. OLD CLAIM, must be re-checked before go-live; the 2023 catalogs do not repeat it. The IFU says \"abutments\"; applying that to the SMARTbase (a ti-base abutment) is our reading, and the scan adapter and analog are not fitted. No part numbers in the IFU.')))
    inst['fitsConnectionIds']=sorted(set(inst['fitsConnectionIds'])|{'conn-nobel-cc'})
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/82-implantdirect.json','w'),indent=1,ensure_ascii=False)
print(len(systems),sum(len(s['platforms']) for s in systems),len(instruments))
