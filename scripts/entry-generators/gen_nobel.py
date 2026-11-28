import json
CAT='src-nobel-catalog-2425'; CCO='src-nobel-cc-overview-251'; ELOS='src-elos-overview'
conns=[
 dict(id='conn-nobel-trioval',name='Nobel trioval (N1)',type='trioval-conical',claim=dict(src=CAT,page=6,section=None,quote='Trioval conical connection')),
 dict(id='conn-nobel-cc',name='Nobel conical (CC)',type='conical-hex',claim=dict(src=CAT,page=6,section=None,quote='Conical connection',extraSrc=[dict(src='src-fda-k173418',page=14,quote='has the same internal conical connection (previously named Internal Hex) as the NobelActive Implants')],note='FDA 510(k) K173418: the CC connection was previously named Internal Hex; chart draws a cone with an internal hex (original schematic).')),
 dict(id='conn-nobel-exhex',name='Nobel external hex',type='external-hex',claim=dict(src=CAT,page=6,section=None,quote='External hex')),
 dict(id='conn-nobel-tri',name='Nobel tri-channel',type='tri-channel',claim=dict(src=CAT,page=7,section=None,quote='Tri-channel')),
]
for c in conns: c['claim'].pop('section')
# system: id, line, conn, level, intro page, intro quote, link quote (prosthetics xref), platforms [(id,label,[(mm,src,page,quote)], platclaim)]
def P(pid,label,claimsrc,claimpage,claimquote,diams):
    return dict(id=pid,label=label,claim=dict(src=claimsrc,page=claimpage,quote=claimquote),
                implantDiameters=[dict(mm=m,src=claimsrc,page=claimpage,quote=claimquote) for m in diams])
systems=[]
def S(sid,line,conn,intro_page,intro_quote,link_quote,plats,notes=None):
    systems.append(dict(id=sid,manufacturer='Nobel Biocare',line=line,productStatus='current',level='bone-level',connectionId=conn,
      claims=[dict(src=CAT,page=intro_page,quote=intro_quote,note='Listed in the 2024/2025 product catalog (basis for productStatus = current).')],
      platforms=plats,notes=notes,_link=(intro_page,link_quote)))
q='NP RP RP 3.5 4.0 4.8'
S('sys-nobel-n1','Nobel Biocare N1 (TCC)','conn-nobel-trioval',8,'Nobel Biocare N1™ system','All prosthetic components for trioval conical connection listed on page 54',
  [P('np','NP',CAT,9,q,['3.5']),P('rp','RP',CAT,9,q,['4.0','4.8'])])
def ccrow(pl,impl,first):
    return f'{pl} {impl} mm {first}'
S('sys-nobel-active','NobelActive','conn-nobel-cc',12,'NobelActive®','All prosthetic components for conical connection listed on page 68',
  [P('3.0','3.0',CCO,2,'3.0 3.0 mm 300240',['3.0']),P('np','NP',CCO,2,'NP 3.5 3.5 mm 300244',['3.5']),
   dict(P('rp','RP',CCO,2,'RP 4.3 4.3 mm 300250',['4.3']),implantDiameters=[dict(mm='4.3',src=CCO,page=2,quote='RP 4.3 4.3 mm 300250'),dict(mm='5.0',src=CCO,page=2,quote='RP 5.0 5.0 mm 300256')]),
   P('wp','WP',CCO,2,'WP 5.5 5.5 mm 300262',['5.5'])])
S('sys-nobel-parallel-cc','NobelParallel Conical Connection','conn-nobel-cc',16,'NobelParallel™ Conical Connection','All prosthetic components for conical connection listed on page 68',
  [P('np','NP',CCO,2,'NP 3.5 3.75 mm 300295',['3.75']),
   dict(P('rp','RP',CCO,2,'RP 4.3 4.3 mm 300302',['4.3']),implantDiameters=[dict(mm='4.3',src=CCO,page=2,quote='RP 4.3 4.3 mm 300302'),dict(mm='5.0',src=CCO,page=2,quote='RP 5.0 5.0 mm 300309')]),
   P('wp','WP',CCO,2,'WP 5.5 5.5 mm 300316',['5.5'])])
S('sys-nobel-replace-cc','NobelReplace Conical Connection','conn-nobel-cc',20,'NobelReplace® Conical Connection','All prosthetic components for conical connection listed on page 68',
  [P('np','NP',CCO,2,'NP 3.5 3.5 mm 300337',['3.5']),
   dict(P('rp','RP',CCO,2,'RP 4.3 4.3 mm 300342',['4.3']),implantDiameters=[dict(mm='4.3',src=CCO,page=2,quote='RP 4.3 4.3 mm 300342'),dict(mm='5.0',src=CCO,page=2,quote='RP 5.0 5.0 mm 300347')])])
q='NP RP RP WP 3.3 3.75 4.0 5.0'
S('sys-nobel-branemark','Brånemark System Mk III','conn-nobel-exhex',24,'Brånemark System® Mk III TiUnite®','All prosthetic components for external hex listed on page 90',
  [P('np','NP',CAT,25,q,['3.3']),P('rp','RP',CAT,25,q,['3.75','4.0']),P('wp','WP',CAT,25,q,['5.0'])])
q='NP RP RP WP WP 3.3 4.0 5.0 5.0 6.0'
S('sys-nobel-speedy-groovy','NobelSpeedy Groovy','conn-nobel-exhex',28,'NobelSpeedy® Groovy','All prosthetic components for external hex listed on page 90',
  [P('np','NP',CAT,28,q,['3.3']),P('rp','RP',CAT,28,q,['4.0','5.0']),P('wp','WP',CAT,28,q,['5.0','6.0'])])
q='NP RP WP 6.0 3.5 4.3 5.0'
S('sys-nobel-replace-select-tapered','Replace Select Tapered','conn-nobel-tri',32,'Replace Select™ Tapered (PMC)','All prosthetic components for tri-channel listed on page 104',
  [P('np','NP',CAT,33,q,['3.5']),P('rp','RP',CAT,33,q,['4.3']),P('wp','WP',CAT,33,q,['5.0']),
   dict(id='6.0',label='6.0',claim=dict(src=CAT,page=33,quote=q),implantDiameters=[])])
q='NP RP 3.5 4.0'
S('sys-nobel-replace-select-tc','Replace Select TC','conn-nobel-tri',36,'Replace Select™ TC','All prosthetic components for tri-channel listed on page 104',
  [P('np','NP',CAT,37,q,['3.5']),P('rp','RP',CAT,37,q,['4.0'])])
# fix the 6.0 platform: implant diameter not given in the header row
systems[-2]['platforms'][3]['note']='Catalog header lists platform 6.0 without a separate implant diameter figure.'


# ---- older tri-channel lines (Max 2026-11-28: include in Stage 1). Source: IFU6002 (2026-07-30) p.20, IFU1097 table.
IFU='src-nobel-ifu6002'; SEC='Implant Retrieval Instruments and Implant Rescue Collars Compatibility'
qNP='Internal Tri-Channel NP Replace Select™ TC Replace Select™ Straight NobelSpeedy® Replace NobelReplace® Straight Replace Select™ Tapered'
qRP='RP Replace Select™ TC Replace Select™ Straight NobelSpeedy® Replace NobelReplace® Straight Replace Select™ Tapered'
qTap='NobelReplace® Tapered Groovy NobelReplace® Tapered PS RP Replace Select™ TC'
LEGACY=set(); LEGACY_NOTE='Older line not in the 2024/2025 catalog. Fit is inferred from the shared tri-channel platform: the catalog lists this part for tri-channel by platform, and IFU6002 lists this line as Internal Tri-Channel at this platform. Not a direct statement for this line.'
def LP(pid,label,q,wq):
    return dict(id=pid,label=label,claim=dict(src=IFU,page=20,section=SEC,quote=(q if pid!='wp' else wq)),implantDiameters=[])
for sid,line,wq,nq,rq in [('sys-nobel-replace-select-straight','Replace Select Straight','Internal Tri-Channel WP Replace Select™ Straight',qNP,qRP),
                          ('sys-nobel-speedy-replace','NobelSpeedy Replace','NobelSpeedy® Replace',qNP,qRP),
                          ('sys-nobel-replace-straight','NobelReplace Straight','NobelReplace® Straight',qNP,qRP),
                          ('sys-nobel-replace-tapered','NobelReplace Tapered (incl. Groovy, PS)','NobelReplace® Tapered',qTap,qTap)]:
    plats=[LP('np','NP',nq,wq),LP('rp','RP',rq,wq),LP('wp','WP',nq,wq)]
    for pl in plats:
        if pl['id']=='wp':
            pl['claim']['note']='WP row of the IFU1097 table (checked on the rendered page); the extracted text interleaves columns, so the quote alone does not name the platform.'
            if sid!='sys-nobel-replace-select-straight': pl['claim']['ready']=False
    if sid=='sys-nobel-replace-tapered':
        plats[0]['claim']['note']='NP row lists "NobelReplace Tapered Groovy" and "NobelReplace Tapered PS" (rendered page checked).'
        plats[1]['claim']['ready']=False
        plats[1]['claim']['note']='RP row lists "NobelReplace Tapered Groovy" and "NobelReplace Tapered PS" (rendered page checked); the extracted text interleaves columns, so the quote is from the NP/RP boundary.'
    systems.append(dict(id=sid,manufacturer='Nobel Biocare',line=line,productStatus='discontinued-still-restored',level='bone-level',connectionId='conn-nobel-tri',
      claims=[dict(src=IFU,page=20,section=SEC,quote=nq,note='Not in the 2024/2025 product catalog; listed as Internal Tri-Channel in the 2026 compatibility IFU (basis for "discontinued, still restored").')],
      platforms=plats,notes='Older tri-channel line. No 6.0 platform listed for it in IFU6002 p.20.',_link=(IFU,20,nq)))
    LEGACY.add(sid)

sysplat={s['id']:[p['id'] for p in s['platforms']] for s in systems}
link={s['id']:s['_link'] for s in systems}
byconn={}
for s in systems: byconn.setdefault(s['connectionId'],[]).append(s['id'])

instruments=[]
def fits_for(conn,plat,src,page,section,quote,**kw):
    out=[]
    for sid in byconn[conn]:
        if plat not in sysplat[sid]: continue
        lk=link[sid]
        lsrc,lp,lq=(CAT,)+tuple(lk) if len(lk)==2 else lk
        if sid in LEGACY:
            lq=[pp for pp in next(x for x in systems if x['id']==sid)['platforms'] if pp['id']==plat][0]['claim']['quote']
        f=dict(sys=sid,plat=plat,src=src,page=page,section=section,quote=quote)
        f.update(kw)
        if sid in LEGACY:
            f['ready']=False
            f['note']=((f.get('note')+' ') if f.get('note') else '')+LEGACY_NOTE
        extra=list(kw.get('extraSrc',[]))+[dict(src=lsrc,page=lp,quote=lq)]
        f['extraSrc']=extra
        out.append(f)
    return out
def I(iid,kind,name,manu,arts,conn,fits,note=None,rel=None):
    if rel:
        for f in fits: f['rel']=rel
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=manu,articleNumbers=arts,fitsConnectionIds=[conn] if manu=='Nobel Biocare' else [],fits=fits,note=note))

# ---- CC (catalog p82, p76, p71)
cc=[('3.0','36791','38188','PMA-NBA30-1','IO 2B-D SA',None,'300456',None),
    ('np','36697','38189','PMA-NBA35-1','IO 2B-A SA','IO 2B-A','300457','300470'),
    ('rp','36698','38190','PMA-NBA43-1','IO 2B-B SA','IO 2B-B','300458','300471'),
    ('wp','37879','38191','PMA-NBA60-1','IO 2B-C SA','IO 2B-C','300459','300472')]
lab={'3.0':'3.0','np':'NP','rp':'RP','wp':'WP'}
elos_cc={'3.0':'3.0 IO 2B-D SA PMA-NBA30-1','np':'NP PMA-NBA35-1 PMB-NBA35-1','rp':'RP PMA-NBA43-1 PMB-NBA43-1','wp':'WP PMA-NBA60-1 PMB-NBA60-1'}
for pl,plaster,printed,elos,io1,io2,d1,d2 in cc:
    L=lab[pl]; row=f'{L} {plaster} {printed}'
    I(f'inst-nobel-cc-{pl}-replica','analog',f'CC {L} Implant Replica (plaster model)','Nobel Biocare',[plaster],'conn-nobel-cc',
      fits_for('conn-nobel-cc',pl,CAT,82,'Implant replicas',row))
    I(f'inst-nobel-cc-{pl}-replica-3dp','analog',f'CC {L} Implant Replica (3D printed model)','Nobel Biocare',[printed],'conn-nobel-cc',
      fits_for('conn-nobel-cc',pl,CAT,82,'Implant replicas',row))
    I(f'inst-elos-nobel-cc-{pl}-analog','analog',f'Elos Accurate® analog {elos} (3D printed model, Nobel CC {L})','Elos Medtech',[elos],'conn-nobel-cc',
      fits_for('conn-nobel-cc',pl,CAT,82,'Elos Accurate® analogs',f'{L} {elos}',extraSrc=[dict(src=ELOS,page=1,quote=elos_cc[pl])]),
      note='Third-party part listed in the Nobel Biocare catalog and in the Elos product overview.',rel='third-party')
    ios=[io1]+([io2] if io2 else [])
    I(f'inst-elos-nobel-cc-{pl}-io-scanbody','scan-body',f'Elos Accurate® IO scan body (intra-oral position locator) {" / ".join(ios)}, Nobel CC {L}','Elos Medtech',ios,'conn-nobel-cc',
      fits_for('conn-nobel-cc',pl,CAT,82,'Elos Accurate® intra-oral position locators',f'{L} {" ".join(ios)}'),
      note='SA = single-unit; without SA = single and multiple-unit (per catalog column headings). Third-party part listed in the Nobel Biocare catalog.',rel='third-party')
    ds=[d1]+([d2] if d2 else [])
    I(f'inst-nobel-cc-{pl}-desktop-locator','scan-body',f'CC {L} Position locator, desktop (lab scanner only)','Nobel Biocare',ds,'conn-nobel-cc',
      fits_for('conn-nobel-cc',pl,CAT,82,'Position locator',f'{L} {" ".join(ds)}' if d2 else f'{L} {d1}'),
      note='Catalog: "For desktop workflow only" with DTX software and LS3 or NobelProcera 2G scanner. Not an intra-oral scan body.')
ub=[('np','38213 38216 38221 301101 301104','301235 301362'),('rp','38214 38217 38221 301102 301105','301236 301363'),('wp','38215 38218 38222 301103 301106','301237 301364')]
def ub_add(prefix,conn,page,rows,extra_note=''):
    for pl,eng,neng in rows:
        L=lab.get(pl,pl); e=eng.split(); arts=[a for i,a in enumerate(e) if i!=2]
        I(f'inst-nobel-{prefix}-{pl}-ub-eng','ti-base',f'Universal Base engaging {L} ({prefix.upper()})','Nobel Biocare',arts,conn,
          fits_for(conn,pl,CAT,page,'Universal base engaging',f'{L} {eng}'),
          note='1.5 mm and 3.0 mm gingival heights; EU/RoW articles co-packed with burn-out coping, US articles with clinical screw only.'+extra_note)
        n=neng.split()
        I(f'inst-nobel-{prefix}-{pl}-ub-noneng','ti-base',f'Universal Base non-engaging {L} ({prefix.upper()})','Nobel Biocare',n,conn,
          fits_for(conn,pl,CAT,page,'Universal base non-engaging',f'{L} {neng}'),note='Conical design / straight design.')
ub_add('cc','conn-nobel-cc',76,ub)
# Unigrip driver for CC / EH / TC
def unigrip(conn,page,tag,plats):
    fits=[]
    for pl in plats:
        fits+=fits_for(conn,pl,CAT,page,None,'Screwdriver machine UniGrip™',ready=False,
            note='Catalog lists the Unigrip screwdriver under "Required tools" for this connection and marks Universal Base/abutment screws with the Uni symbol; not a per-platform statement. Needs Max to confirm.')
    I(f'inst-nobel-unigrip-{tag}','driver',f'Unigrip™ screwdriver, machine and manual ({tag.upper()})','Nobel Biocare',['29151','29152','29153','29154','29148','29149','29150'],conn,fits,
      note='Drives Unigrip abutment/clinical screws (e.g. Universal Base), not the implant.')
unigrip('conn-nobel-cc',71,'cc',['3.0','np','rp','wp'])

# ---- N1 (p60, p57, p59)
for pl,plaster,printed,loc,ua in [('np','300962','300964','300976',['300946','300947']),('rp','300963','300965','300977',['300948','300949'])]:
    L=lab[pl]; row=f'{L} {plaster} {printed}'
    I(f'inst-nobel-n1-{pl}-replica','analog',f'N1 {L} Implant Replica (plaster model)','Nobel Biocare',[plaster],'conn-nobel-trioval',fits_for('conn-nobel-trioval',pl,CAT,60,'Implant replicas',row))
    I(f'inst-nobel-n1-{pl}-replica-3dp','analog',f'N1 {L} Implant Replica (3D printed model)','Nobel Biocare',[printed],'conn-nobel-trioval',fits_for('conn-nobel-trioval',pl,CAT,60,'Implant replicas',row))
    I(f'inst-nobel-n1-{pl}-locator','scan-body',f'N1 {L} Position locator (intra-oral & desktop, single-unit)','Nobel Biocare',[loc],'conn-nobel-trioval',
      fits_for('conn-nobel-trioval',pl,CAT,60,'Position locators',f'{L} {loc}'))
    I(f'inst-nobel-n1-{pl}-universal-abutment','ti-base',f'N1 {L} Universal abutment engaging','Nobel Biocare',ua,'conn-nobel-trioval',
      fits_for('conn-nobel-trioval',pl,CAT,59,'Universal abutments',f'{L} {ua[0]} {ua[1]}',ready=False,
        note='Catalog name is "Universal abutment engaging"; treating it as the N1 ti-base is our reading, not a catalog statement. Max to confirm.'),
      note='1.5 mm and 3.0 mm heights.')
fits=[]
for pl in ['np','rp']:
    fits+=fits_for('conn-nobel-trioval',pl,CAT,57,None,'Omnigrip™ mini',ready=False,note='Catalog lists Omnigrip mini screwdrivers under "Required tools" (O-Mini, 20 Ncm) in the trioval conical connection section; not a per-platform statement. Needs Max to confirm.')
I('inst-nobel-omnigrip-mini','driver','Omnigrip™ mini screwdriver, machine and manual (N1)','Nobel Biocare',['300852','300853','300854','300855','300856'],'conn-nobel-trioval',fits,
  note='Drives O-Mini clinical/lab screws on N1, not the implant.')

# ---- External hex (p102, p96, p93)
eh={'np':('31158','PMA-BRA35-1','IO 6A-A','300460 300463','SB-BRA35-1'),'rp':('31159','PMA-BRA41-1','IO 6A-B','300461 300464','SB-BRA41-1'),'wp':('31160','PMA-BRA51-1','IO 6A-C','300462 300465','SB-BRA51-1')}
for pl,(plaster,elos,io,desk,sb) in eh.items():
    L=lab[pl]
    I(f'inst-nobel-eh-{pl}-replica','analog',f'External hex {L} Implant Replica (plaster model)','Nobel Biocare',[plaster],'conn-nobel-exhex',fits_for('conn-nobel-exhex',pl,CAT,102,'Implant replicas',f'{L} {plaster}'))
    I(f'inst-elos-nobel-eh-{pl}-analog','analog',f'Elos Accurate® analog {elos} (3D printed model, Nobel external hex {L})','Elos Medtech',[elos],'conn-nobel-exhex',
      fits_for('conn-nobel-exhex',pl,CAT,102,'Elos Accurate® analogs',f'{L} {elos}',extraSrc=[dict(src=ELOS,page=1,quote=f'{L} - {sb} {elos}')]),
      note='Third-party part listed in the Nobel Biocare catalog and in the Elos product overview.',rel='third-party')
    I(f'inst-elos-nobel-eh-{pl}-io-scanbody','scan-body',f'Elos Accurate® IO scan body {io} (Nobel external hex {L})','Elos Medtech',[io],'conn-nobel-exhex',
      fits_for('conn-nobel-exhex',pl,CAT,102,'Elos Accurate® intra-oral position locators',f'{L} {io}'),
      note='Listed in the Nobel 2024/2025 catalog. The Elos overview says IO scan bodies are being phased out in 2025 (replaced by ScanBody22) except for a few systems, and Nobel external hex is not one of them. See CONFLICTS.md.',rel='third-party')
    I(f'inst-elos-nobel-eh-{pl}-scanbody22','scan-body',f'Elos ScanBody22™ {sb} (Nobel Brånemark System {L})','Elos Medtech',[sb],'conn-nobel-exhex',
      fits_for('conn-nobel-exhex',pl,ELOS,1,None,f'{L} - {sb} {elos}',ready=False,checkArticles=True,
        note='Only source is the Elos (RoW) product overview row for Brånemark System; a second, independent source is needed. US availability not stated.'),
      rel='third-party',note='Elos overview lists this under "Brånemark System (Known as External Hex connection)". Not in the Nobel catalog.')
    I(f'inst-nobel-eh-{pl}-desktop-locator','scan-body',f'External hex {L} Position locator, desktop (lab scanner only)','Nobel Biocare',desk.split(),'conn-nobel-exhex',
      fits_for('conn-nobel-exhex',pl,CAT,102,'Position locator',f'{L} {desk}'),note='Catalog: "For desktop workflow only" with DTX software and LS3 or NobelProcera 2G scanner. Not an intra-oral scan body.')
ub_add('eh','conn-nobel-exhex',96,[('np','38227 38230 38221 301107 301110','301240 301367'),('rp','38228 38231 38221 301108 301111','301241 301368')])
# WP external hex has '-' in the burn-out column
for pl,row,arts,neng in [('wp','WP 38229 38232 - 301109 301112',['38229','38232','301109','301112'],'301242 301369')]:
    I('inst-nobel-eh-wp-ub-eng','ti-base','Universal Base engaging WP (EH)','Nobel Biocare',arts,'conn-nobel-exhex',fits_for('conn-nobel-exhex','wp',CAT,96,'Universal base engaging',row),
      note='1.5 mm and 3.0 mm gingival heights; EU/RoW articles co-packed with burn-out coping, US articles with clinical screw only.')
    I('inst-nobel-eh-wp-ub-noneng','ti-base','Universal Base non-engaging WP (EH)','Nobel Biocare',neng.split(),'conn-nobel-exhex',fits_for('conn-nobel-exhex','wp',CAT,96,'Universal base non-engaging',f'WP {neng}'),note='Conical design / straight design.')
unigrip('conn-nobel-exhex',93,'eh',['np','rp','wp'])

# ---- Tri-channel (p116, p110, p107)
lab['6.0']='6.0'
tc={'np':('29498','PMA-NBR35-1','IO 2A-A','300452 300466','SB-NBR35-1'),'rp':('29500','PMA-NBR43-1','IO 2A-B','300453 300467','SB-NBR43-1'),
    'wp':('29502','PMA-NBR50-1','IO 2A-C','300454 300468','SB-NBR50-1'),'6.0':('29995','PMA-NBR60-1','IO 2A-D','300455 300469','SB-NBR60-1')}
for pl,(plaster,elos,io,desk,sb) in tc.items():
    L=lab[pl]
    I(f'inst-nobel-tc-{pl}-replica','analog',f'Tri-channel {L} Implant Replica (plaster model)','Nobel Biocare',[plaster],'conn-nobel-tri',fits_for('conn-nobel-tri',pl,CAT,116,'Implant replicas',f'{L} {plaster}'))
    I(f'inst-elos-nobel-tc-{pl}-analog','analog',f'Elos Accurate® analog {elos} (3D printed model, Nobel tri-channel {L})','Elos Medtech',[elos],'conn-nobel-tri',
      fits_for('conn-nobel-tri',pl,CAT,116,'Elos Accurate® analogs',f'{L} {elos}',extraSrc=[dict(src=ELOS,page=1,quote=f'{L} - {sb} {elos}')]),
      note='Third-party part listed in the Nobel Biocare catalog and in the Elos product overview.',rel='third-party')
    I(f'inst-elos-nobel-tc-{pl}-io-scanbody','scan-body',f'Elos Accurate® IO scan body {io} (Nobel tri-channel {L})','Elos Medtech',[io],'conn-nobel-tri',
      fits_for('conn-nobel-tri',pl,CAT,116,'Elos Accurate® intra-oral position locators',f'{L} {io}'),
      note='Listed in the Nobel 2024/2025 catalog. The Elos overview says IO scan bodies are being phased out in 2025 (replaced by ScanBody22) except for a few systems, and Nobel tri-channel is not one of them. See CONFLICTS.md.',rel='third-party')
    I(f'inst-elos-nobel-tc-{pl}-scanbody22','scan-body',f'Elos ScanBody22™ {sb} (Nobel tri-channel {L})','Elos Medtech',[sb],'conn-nobel-tri',
      fits_for('conn-nobel-tri',pl,ELOS,1,None,f'{L} - {sb} {elos}',ready=False,
        note='Only source is the Elos (RoW) product overview row for Replace (internal tri-channel); a second, independent source is needed. US availability not stated.'),
      rel='third-party',note='Elos overview lists this under "Replace® (Known as Internal Tri-Channel connection)". Not in the Nobel catalog.')
    I(f'inst-nobel-tc-{pl}-desktop-locator','scan-body',f'Tri-channel {L} Position locator, desktop (lab scanner only)','Nobel Biocare',desk.split(),'conn-nobel-tri',
      fits_for('conn-nobel-tri',pl,CAT,116,'Position locator',f'{L} {desk}'),note='Catalog: "For desktop workflow only" with DTX software and LS3 or NobelProcera 2G scanner. Not an intra-oral scan body.')
ub_add('tc','conn-nobel-tri',110,[('np','38171 38174 38221 301452 301453','301243 301370'),('rp','38172 38225 38221 301454 301455','301244 301371'),('wp','38173 38226 38222 301456 301457','301245 301372')],
  extra_note=' Tri-channel US articles are 3.0 mm and 5.5 mm per the catalog column headings.')
I('inst-nobel-tc-6.0-ub-eng','ti-base','Universal Base engaging 6.0 (TC, US only)','Nobel Biocare',['301458','301459'],'conn-nobel-tri',
  fits_for('conn-nobel-tri','6.0',CAT,110,'Universal base engaging','6.0 - - - 301458 301459'),note='US articles only (3.0 mm and 5.5 mm); no EU/RoW article listed for 6.0.')
unigrip('conn-nobel-tri',107,'tc',['np','rp','wp','6.0'])


# ---- 2026 scan body 2-pager (GMT 103986)
SB2='src-nobel-scanbody-2pager'
for pl,arts,q,nt in [('3.0',['301931'],'3.0 301931 - IO 2B-D SA',None),('np',['301932','302254'],'NP 301932 302254 IO 2B-A SA',None),
                     ('rp',['301933','302255'],'RP 301933 302255 IO 2B-B SA',None),
                     ('wp',['301934','302256'],'WP 301933 302256 IO 2B-C SA','The 2026 scan body overview prints 301933 for WP single-unit (same as RP). The Universal Base overview 2025 p.3 prints 301934 in the WP column, and Max confirms 301934 (2026-11-28). See CONFLICTS.md.')]:
    L=lab[pl]
    kw={'checkArticles':pl!='wp','extraSrc':[] if pl=='3.0' else [dict(src='src-nobel-ub-overview-2025',page=3,quote='Nobel Biocare Scanbody 301932 301933 301934')]}
    if nt: kw['note']=nt
    I(f'inst-nobel-cc-{pl}-scanbody','scan-body',f'Nobel Biocare scan body, conical connection {L} (intraoral & desktop)','Nobel Biocare',arts,'conn-nobel-cc',
      fits_for('conn-nobel-cc',pl,SB2,1,None,q,**kw),
      note='From the 2026 scan body overview (GMT 103986). First number = single-unit, second = multiple-unit. Not in the May 2026 catalog digital update; see CONFLICTS.md. The overview says Unigrip Plus is used for all Nobel conical connection scan bodies (no article number given).')
ioq={('conn-nobel-cc','3.0'):'3.0 301931 - IO 2B-D SA',('conn-nobel-cc','np'):'NP 301932 302254 IO 2B-A SA',('conn-nobel-cc','rp'):'RP 301933 302255 IO 2B-B SA',('conn-nobel-cc','wp'):'WP 301933 302256 IO 2B-C SA'}
for pl,(plaster,elos,io,desk,sb) in tc.items(): ioq[('conn-nobel-tri',pl)]=f'{lab[pl]} - - {io} {io} {plaster}'
for pl,(plaster,elos,io,desk,sb) in eh.items(): ioq[('conn-nobel-exhex',pl)]=f'{lab[pl]} - - {io} {io} {plaster}'
for i in instruments:
    if '-io-scanbody' in i['id']:
        for f in i['fits']:
            pl=f['plat']; conn=i['fitsConnectionIds'][0] if i['fitsConnectionIds'] else [c for c,ss in byconn.items() if f['sys'] in ss][0]
            f['extraSrc'].append(dict(src=SB2,page=1,quote=ioq[(conn,pl)]))
fits=[]
for (conn,pl) in ioq:
    fits+=fits_for(conn,pl,SB2,1,None,'Elos Scan bodies require Elos Accurate 0.9 Hex Screwdriver',ready=False,checkArticles=False,
        note='Stated for Elos scan bodies in general, not per platform.',extraSrc=[dict(src=CAT,page=82,quote='Long: C13048')])
I('inst-elos-io-driver','driver','Elos Accurate 0.9 hex screwdriver for IO scan bodies (mini / short / long)','Elos Medtech',['C18512','C13485','C13048'],'conn-nobel-cc',fits,
  rel='third-party',note='Drives the Elos IO scan body screw. Articles from the 2026 Nobel scan body overview and the catalog "IOS driver" column.')

# instrument fits referencing a systems' platform ids '3.0' etc. done. strip helper keys
for s in systems: s.pop('_link')
for s in systems:
    short=s["id"].replace("sys-nobel-","")
    for pl in s["platforms"]: pl["id"]=f"{short}-{pl['id'].replace('.','')}"
for i in instruments:
    for f in i["fits"]: f["plat"]=f"{f['sys'].replace('sys-nobel-','')}-{f['plat'].replace('.','')}"
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('/home/user/implantmatch/data/entries/20-nobel.json','w'),indent=1,ensure_ascii=False)
print(len(systems),len(instruments),sum(len(i['fits']) for i in instruments))
