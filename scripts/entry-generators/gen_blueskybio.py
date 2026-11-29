# Blue Sky Bio entries, Stage 2 group 2. Sources: Blue Sky Bio's own store pages (no current PDF catalog exists; Max accepted
# the store pages as primary). Text exports have no page markers, so every claim cites page 'section' plus a heading.
# Cross-brand statements ("NobelActive Compatible" etc.) are entered only as third-party system claims (ready false);
# no other brand's parts are fitted to BIO platforms here (Max decides the cross-brand mapping separately).
# Not entered: BIO | Quattro, BIO | One Stage, BIO | Trilobe (no source names their connection, platforms or parts),
# BIO | Zygo, BIO | Pterygoid, BIO | TAD; BIO | Max DP (NP/RP) has no parts in the sources.
import json,re
SRC={x['id']:x for x in json.load(open('data/entries/sources.json'))}
_t={}
def text(src):
    if src not in _t: _t[src]=re.sub(r'\s+',' ',open(SRC[src]['textFile']).read().replace('­',''))
    return _t[src]
def C(src,q,section,**kw):
    for s in (q,section):
        if s not in text(src): raise SystemExit(f'"{s}" not found in {src}')
    return dict(src=src,page='section',section=section,quote=q,**kw)
TB,MX,AN,SY,IS='src-g2-bsb-01','src-g2-bsb-02','src-g2-bsb-03','src-g2-bsb-04','src-g2-bsb-08'
M='Blue Sky Bio'
SEC_IS='Implant Systems'; SEC_MX='BIO|Max & ForteDigital Base Abutments'; SEC_TB='SKY-Base Titanium Base Abutments'; SEC_AN='Analogs'
def TP(src,q,sec,who,extra=None):
    return C(src,q,sec,rel='third-party',ready=False,extraSrc=extra or [],
             note=f'Blue Sky Bio states its {who}. This is Blue Sky Bio\'s claim about another brand\'s system, not a statement by that brand; no fits of other brands\' parts are entered from it.')
conns=[
 dict(id='conn-bsb-max',name='BIO | Max / Forte NP connection',type='conical-hex',
   claim=C(MX,'Non-Hex Conical Seal SKY-Base Titanium Base Abutment, 1mm collar, NP',SEC_MX,ready=False,
     note='The store names a conical seal and sells "Non-Hex" (non-engaging) parts beside engaging ones, which implies a conical connection with a hex; the store does not describe the connection in words. Type inferred; Max to confirm.')),
 dict(id='conn-bsb-ih',name='BIO | Internal Hex',type='internal-hex',
   claim=C(AN,'Blue Sky Bio Internal Hex implants, prosthetics and instrumentation',SEC_AN,note='Type taken from the line name.')),
 dict(id='conn-bsb-conus',name='BIO | Conus 12',type='conical',
   claim=C(TB,'BIO | Conus 12 implants, prosthetics and instrumentation',SEC_TB,ready=False,
     note='Type inferred from the line name "Conus 12"; the store page does not describe the connection or its anti-rotation feature.')),
]
systems=[
 dict(id='sys-bsb-max',manufacturer=M,line='BIO | Max (NP)',productStatus='current',level='bone-level',connectionId='conn-bsb-max',
   claims=[TP(IS,'BIO | Max NobelActive ® Compatible',SEC_IS,'BIO | Max as "NobelActive Compatible" (Implant Systems page)',
              [C(MX,'BIO | Max & Forte Prosthetics are compatible with NobelActive ® NP implant platform.',SEC_MX)]),
           C(SY,'BIO | Max NP offers the advantage of a single platform for all implant diameters.','BIO | Max Systems')],
   notes='BIO | Max NP has one platform for all implant diameters. A separate BIO | Max DP line (NP and RP platforms) exists per the BIO Max Systems page but no DP parts are in the sources, so it is not entered; the store does not say whether these NP parts also fit Max DP NP implants. Blue Sky Bio: "does not manufacture parts compatible with NobelBiocare 3.0 and 5.5 platforms."',
   platforms=[dict(id='bsb-max-np',label='NP, single platform (BIO | Max)',claim=C(SY,'BIO | Max NP offers the advantage of a single platform for all implant diameters.','BIO | Max Systems'),implantDiameters=[])]),
 dict(id='sys-bsb-forte',manufacturer=M,line='BIO | Forte (NP)',productStatus='current',level='bone-level',connectionId='conn-bsb-max',
   claims=[TP(IS,'BIO | Forte NobelActive ® Compatible',SEC_IS,'BIO | Forte as "NobelActive Compatible" (Implant Systems page)',
              [C(MX,'BIO | Max & Forte Prosthetics are compatible with NobelActive ® NP implant platform.',SEC_MX)])],
   notes='The store sells one set of digital parts for "BIO|Max & Forte" (NP). Kept as its own line because the Implant Systems page lists it separately.',
   platforms=[dict(id='bsb-forte-np',label='NP (BIO | Forte)',claim=C(MX,'BIO | Max & Forte implants are prosthetically compatible with NobelActive',SEC_MX,
       note='The Max & Forte parts page is for the NP platform; Forte having only an NP platform is read from this page, not stated as a platform list.'),implantDiameters=[])]),
 dict(id='sys-bsb-ih',manufacturer=M,line='BIO | Internal Hex',productStatus='current',level='bone-level',connectionId='conn-bsb-ih',
   claims=[TP(IS,'BIO | Internal Hex Implant Direct and Zimmer Compatible',SEC_IS,'BIO | Internal Hex as "Implant Direct and Zimmer Compatible" (Implant Systems page)',
              [C(AN,'Blue Sky Bio Internal Hex implants, prosthetics and instrumentation are fully compatible with Implant Direct’s Legacy® implant system',SEC_AN)])],
   notes='Platforms 3.5 and 4.5 from the analogs page. No BIO Internal Hex scan body, ti-base or driver is in the sources.',
   platforms=[dict(id=f'bsb-ih-{k}',label=f'{d} platform (BIO | Internal Hex)',claim=C(AN,f'{d} Implant Level Analog, scannable',SEC_AN,ready=False,note='Platform size named on the Analogs page. That page does not name the product line: the link to BIO | Internal Hex is inferred from the BIH code prefix and the page-footer sentence about Internal Hex implants.'),implantDiameters=[]) for k,d in [('35','3.5'),('45','4.5')]]),
 dict(id='sys-bsb-conus',manufacturer=M,line='BIO | Conus 12',productStatus='current',level='bone-level',connectionId='conn-bsb-conus',
   claims=[TP(IS,'BIO | Conus 12 Astra OsseoSpeed TX Compatible',SEC_IS,'BIO | Conus 12 as "Astra OsseoSpeed TX Compatible" (Implant Systems page)',
              [C(TB,'BIO | Conus 12 implants, prosthetics and instrumentation are fully compatible with Astra Tech’s OsseoSpeed™ TX Dental implant system.',SEC_TB)])],
   notes='Platforms 3.0, 3.5/4.0 and 4.5/5.0 (named on the SKY-Base listing). No Conus 12 analog or driver is in the sources.',
   platforms=[dict(id=f'bsb-conus-{k}',label=f'Conus {d} Platform (BIO | Conus 12)',claim=C(TB,f'SKY-Base Titanium Base Abutment, 1mm collar, Conus {d} Platform',SEC_TB),implantDiameters=[]) for k,d in [('30','3.0'),('3540','3.5/4.0'),('4550','4.5/5.0')]]),
]
instruments=[]
def I(iid,kind,name,arts,fits,conn,note=None,manu=M):
    for a in arts:
        for f in fits:
            if a not in text(f['src']): raise SystemExit(f'{a} not in {f["src"]}')
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=manu,articleNumbers=arts,fitsConnectionIds=[conn],fits=fits,note=note))
MAXP=[('sys-bsb-max','bsb-max-np'),('sys-bsb-forte','bsb-forte-np')]
FN='Listed on the "BIO|Max & Forte" digital parts page for NP.'
I('inst-bsb-max-skybase','ti-base','SKY-Base Titanium Base Abutment NP, collars 1/1.8/2.8/4/5 mm',['ABJHNP10','ABJHNP18','ABJHNP28','ABJHNP40','ABJHNP50'],
  [dict(sys=s,plat=p,**C(MX,'SKY-Base Titanium Base Abutment, 1mm collar, NP (includes abutment screw)',SEC_TB),note=FN) for s,p in MAXP],'conn-bsb-max',
  note='Includes abutment screw (spare: SRJH). Non-hex conical seal version ABJHNPNC was "Temporarily Unavailable" in the snapshot and is not entered.')
I('inst-bsb-max-miniskybase','ti-base','Mini SKY-Base Titanium Base Abutment NP, collars 0.6/2.8 mm',['ABJHNPMI','ABJHNPMI28'],
  [dict(sys=s,plat=p,**C(MX,'Mini SKY-Base Titanium Base Abutment, .6 collar, NP',SEC_TB),note=FN) for s,p in MAXP],'conn-bsb-max')
I('inst-bsb-max-dsb','scan-body','Digital Scan Body NP, short (MIJHD, gingival height up to 4 mm) and long (MIJH, over 4 mm)',['MIJHD','MIJH'],
  [dict(sys=s,plat=p,**C(MX,'Digital Scan Body, Short, NP',SEC_MX),extraSrc=[C(MX,'Digital Scan Body, Long, NP',SEC_MX)],note=FN) for s,p in MAXP],'conn-bsb-max',
  note='MIJH doubles as a conventional impression transfer (store text).')
I('inst-bsb-max-dess-sb','scan-body','DESS Digital Scan Body, Max NP (sold by Blue Sky Bio)',['52.041'],
  [dict(sys=s,plat=p,**C(MX,'DESS Digital Scan Body, Max NP',SEC_MX),ready=False,note=FN+' Made by DESS, listed for Max NP by Blue Sky Bio on its own store. Only one source (Blue Sky Bio) for a part made by another company, so not marked verified.') for s,p in MAXP],'conn-bsb-max',manu='DESS (sold by Blue Sky Bio)')
I('inst-bsb-max-analog','analog','Implant Level Analog NP, scannable',['BDSJH'],
  [dict(sys=s,plat=p,**C(MX,'Implant Level Analog, NP, Scannable',SEC_MX),note=FN+' The store calls it "scannable"; it does not say whether it is meant for printed models.') for s,p in MAXP],'conn-bsb-max')
for k,d,code in [('35','3.5','BIH35'),('45','4.5','BIH45')]:
    I(f'inst-bsb-ih-{k}-analog','analog',f'{d} Implant Level Analog, scannable (BIO | Internal Hex)',[code],
      [dict(sys='sys-bsb-ih',plat=f'bsb-ih-{k}',**C(AN,f'{d} Implant Level Analog, scannable {code}',SEC_AN),
            ready=False,note='The store calls it "scannable"; it does not say whether it is meant for printed models. The Analogs page does not name the product line; BIO | Internal Hex is inferred from the BIH prefix and the page footer.')],'conn-bsb-ih')
CON=[('30','3.0','ABDH30','52.023','DESS Scan Body, Conus 3.0 Platform'),('3540','3.5/4.0','ABDH35','52.024','DESS Scan Body, Conus 3.5/4.0 Platform (Aqua)'),('4550','4.5/5.0','ABDH50','52.025','DESS Scan Body, Conus 4.5/5.0 (Lilac)')]
for k,d,tb,ds,dq in CON:
    I(f'inst-bsb-conus-{k}-skybase','ti-base',f'SKY-Base Titanium Base Abutment, 1 mm collar, Conus {d}',[tb],
      [dict(sys='sys-bsb-conus',plat=f'bsb-conus-{k}',**C(TB,f'SKY-Base Titanium Base Abutment, 1mm collar, Conus {d} Platform',SEC_TB))],'conn-bsb-conus',
      note='Includes abutment screw.')
    I(f'inst-bsb-conus-{k}-dess-sb','scan-body',f'DESS Scan Body, Conus {d} (sold by Blue Sky Bio)',[ds],
      [dict(sys='sys-bsb-conus',plat=f'bsb-conus-{k}',**C(TB,dq,SEC_TB),ready=False,note='Made by DESS, listed for the Conus platform by Blue Sky Bio on its own store. Only one source (Blue Sky Bio) for a part made by another company, so not marked verified. CAUTION: the same page says "only abutment level plastic scan bodies should be used. Implant level scan posts should not be used." for SKY-Base work, so Blue Sky Bio recommends OPTICSTB on the SKY-Base instead.')],'conn-bsb-conus',manu='DESS (sold by Blue Sky Bio)')
I('inst-bsb-conus-opticstb','scan-body','Scan Body for SKY-Base Titanium Base Abutments (abutment level)',['OPTICSTB'],
  [dict(sys='sys-bsb-conus',plat=f'bsb-conus-{k}',**C(TB,'Scan Body for SKY-Base Titanium Base Abutments (requires SKY-Base Titanium Base Abutment above)',SEC_TB),
        extraSrc=[C(TB,'For increased accuracy only abutment level plastic scan bodies should be used.',SEC_TB)],
        note='Sits on the SKY-Base, not on the implant: scan after seating the Conus SKY-Base.') for k,*_ in CON],'conn-bsb-conus')
# Cross-brand fits (coordinator decision 2026-11-29), all Blue Sky Bio's own claims: rel third-party, ready false.
NPQ='BIO | Max & Forte Prosthetics are compatible with NobelActive ® NP implant platform.'
for iid in ['inst-bsb-max-skybase','inst-bsb-max-miniskybase','inst-bsb-max-dsb','inst-bsb-max-dess-sb','inst-bsb-max-analog']:
    inst=next(i for i in instruments if i['id']==iid)
    inst['fits'].append(dict(sys='sys-nobel-active',plat='active-np',**C(MX,NPQ,SEC_MX,rel='third-party',ready=False,checkArticles=False,
        extraSrc=[C(IS,'BIO | Max NobelActive ® Compatible',SEC_IS)],
        note='Blue Sky Bio (not Nobel Biocare) says its Max & Forte NP prosthetics fit the NobelActive NP platform. It also says it makes no parts for the NobelActive 3.0 and WP (5.5) platforms. Needs a second, independent source.')))
    inst['fitsConnectionIds']=sorted(set(inst['fitsConnectionIds'])|{'conn-nobel-cc'})
IHQ='Blue Sky Bio Internal Hex implants, prosthetics and instrumentation are fully compatible with Implant Direct’s Legacy® implant system'
for k in ['35','45']:
    inst=next(i for i in instruments if i['id']==f'inst-bsb-ih-{k}-analog')
    inst['fits'].append(dict(sys='sys-id-legacy',plat=f'id-legacy-{k}',**C(AN,IHQ,SEC_AN,rel='third-party',ready=False,checkArticles=False,
        extraSrc=[C(IS,'BIO | Internal Hex Implant Direct and Zimmer Compatible',SEC_IS)],
        note=f'Blue Sky Bio (not Implant Direct) says its Internal Hex line is fully compatible with Implant Direct Legacy. It does not map its platforms to Legacy platforms; {k[0]}.{k[1]} is matched to the Legacy {k[0]}.{k[1]} mm platform by the shared size label only. Needs a second, independent source.')))
    inst['fitsConnectionIds']=sorted(set(inst['fitsConnectionIds'])|{'conn-id-legacy'})
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/88-blueskybio.json','w'),indent=1,ensure_ascii=False)
print(len(systems),sum(len(s['platforms']) for s in systems),len(instruments))
