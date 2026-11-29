# Glidewell HT (formerly Hahn Tapered) entries, Stage 2 group 2.
# Primary: HT Product Catalog PK-5337052 (2025). Restorative Manual PK-5271201 (2025) for drivers and procedures.
# The Glidewell Direct store page is used only for the Digital Implant Analog (not in the PDF catalog).
# No Glidewell ti-base for HT was found in any source (SOURCE-CHECKLIST G2-GL-06); none is entered.
import json,re
SRC={x['id']:x for x in json.load(open('data/entries/sources.json'))}
_pc={}
def pages(src):
    if src not in _pc:
        out={}
        for f in (SRC[src]['textFile'],SRC[src]['textFile'].replace('.txt','.raw.txt')):
            try: t=open(f).read()
            except FileNotFoundError: continue
            if '=====[PAGE ' in t:
                p=re.split(r'=====\[PAGE (\d+)\]=====',t)
                for i in range(1,len(p),2): out[int(p[i])]=out.get(int(p[i]),'')+' ¦ '+re.sub(r'\s+',' ',p[i+1].replace('­',''))
            else: out['section']=re.sub(r'\s+',' ',t.replace('­',''))
        _pc[src]=out
    return _pc[src]
def find(src,s):
    for pg,tx in pages(src).items():
        if s in tx: return pg
    raise SystemExit(f'"{s}" not found in {src}')
def C(src,q,**kw): return dict(src=src,page=find(src,q),quote=q,**kw)
CAT,STORE,MAN='src-g2-gl-01','src-g2-gl-02','src-g2-gl-03'
M='Glidewell (Prismatik Dentalcraft)'
conns=[dict(id='conn-gl-ht',name='Glidewell HT conical internal hex',type='conical-hex',
  claim=C(CAT,'All Glidewell HT Implants feature a conical internal hex connection for a secure prosthetic seal.'))]
# platform key, label, implant diameters, scan body code, analog codes {implant dia: code}
PLAT=[('30','Ø3.0',['3.0'],'70-1190-PRA0054',{'3.0':'70-1190-PRC0035'}),
      ('3543','Ø3.5/4.3',['3.5','4.3'],'70-1190-PRA0055',{'3.5':'70-1190-PRC0036','4.3':'70-1190-PRC0037'}),
      ('50','Ø5.0',['5.0'],'70-1190-PRA0056',{'5.0':'70-1190-PRC0038'}),
      ('60','Ø6.0',['6.0'],'70-1190-PRA0064',{'6.0':'70-1190-PRC0062'}),
      ('70','Ø7.0',['7.0'],'70-1190-PRA0057',{'7.0':'70-1190-PRC0039'})]
def sbq(lab,code): return f'{lab} Implant {code}'
platforms=[]
for k,lab,dias,sb,an in PLAT:
    q=sbq(lab,sb)
    if k=='3543':
        claim=C(CAT,'3.5 mm and 4.3 mm diameter implants share the same restorative platform.',extraSrc=[C(CAT,q)],
          note='Shared for the scan body, temporary, esthetic and multi-unit abutments (one code for Ø3.5/4.3). But the implant analogs (PRC0036 vs PRC0037), healing abutments, impression copings and direction indicators have separate Ø3.5 and Ø4.3 codes in the same catalog.')
    else:
        claim=C(CAT,q,note='Catalog orders parts by implant diameter; the titanium scan body table lists this diameter on its own.'+(' Ø5.0 and Ø6.0 share multi-unit abutments ("Ø5.0/6.0 Implant") but have separate scan bodies, analogs and healing parts, so they are kept as separate platforms.' if k in ('50','60') else ''))
    platforms.append(dict(id=f'gl-{k}',label=f'{lab} implant platform (Glidewell HT)',claim=claim,
        implantDiameters=[dict(mm=d,src=CAT,page=find(CAT,q),quote=q) for d in dias]))
systems=[dict(id='sys-gl-ht',manufacturer=M,line='Glidewell HT (formerly Hahn Tapered)',productStatus='current',level='bone-level',connectionId='conn-gl-ht',
  claims=[C(CAT,'The Glidewell HT™ Implant System, formerly known as the Hahn™ Tapered Implant System',note='Product Catalog PK-5337052-100124, © 2025.')],
  notes='Five restorative platforms named by implant diameter: Ø3.0, Ø3.5/4.3 (shared), Ø5.0, Ø6.0, Ø7.0. Analogs are per implant diameter even on the shared Ø3.5/4.3 platform. No Glidewell HT ti-base was found in the catalog, manual or store page; Glidewell restores with its own milled abutments (titanium abutment blanks).',
  platforms=platforms)]
instruments=[]
def I(iid,kind,name,arts,fits,note=None):
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,fitsConnectionIds=['conn-gl-ht'],fits=fits,note=note))
for k,lab,dias,sb,an in PLAT:
    I(f'inst-gl-{k}-tsb','scan-body',f'Glidewell HT Titanium Scan Body {lab} Implant',[sb],
      [dict(sys='sys-gl-ht',plat=f'gl-{k}',**C(CAT,sbq(lab,sb)),section='Glidewell HT™ Implant Titanium Scan Body',
            extraSrc=[C(MAN,'Each scan body is specific to the restorative')])],
      note='Intraoral or desktop scanning; packaged with a scan body screw, hand-tighten only (Restorative Manual).')
    for d,code in an.items():
        sfx='' if len(an)==1 else f'-{d.replace(".","")}'
        I(f'inst-gl-{k}{sfx}-ia','analog',f'Glidewell HT Implant Analog Ø{d} Implant',[code],
          [dict(sys='sys-gl-ht',plat=f'gl-{k}',**C(CAT,f'Ø{d} Implant {code}'),section='Glidewell HT™ Implant Analog',
                extraSrc=[C(MAN,'Select the appropriate Glidewell HT Implant Analog based on the diameter of the implant seated in the pa-')],
                note=(f'On the shared Ø3.5/4.3 platform the analog is still per implant diameter: use this one for Ø{d} implants only.' if len(an)>1 else None))],
          note='Standard (cast-model) analog. '+('A Digital Implant Analog for Ø6.0 is also sold (see the digital analog entry).' if k=='60' else 'No Digital Implant Analog for this diameter was found in the sources (the store snapshot shows only page 1 of the listing).'))
I('inst-gl-60-dia','analog','Glidewell HT Digital Implant Analog Ø6.0 Implant (printed model)',['70-1190-PRC0063'],
  [dict(sys='sys-gl-ht',plat='gl-60',**C(STORE,'Glidewell HT™ Digital Implant Analog - Ø6.0 Implant 70-1190-PRC0063'),section='Glidewell HT™ Prosthetics',
        extraSrc=[dict(src=STORE,page='section',section='Glidewell HT™ Prosthetics',quote='Glidewell HT™ Digital Implant Analog is a platform-specific replica of a dental implant fixture used in working models')])],
  note='Only source is the Glidewell Direct store listing (page 1 of 13 saved). Digital analogs for other diameters may exist on later store pages but were not captured.')
I('inst-gl-prosdriver','driver','Glidewell HT Prosthetic Driver (Unigrip), 18/24/30/38 mm',['70-1190-PRC0054','70-1190-PRC0055','70-1190-PRC0056','70-1190-PRC0057'],
  [dict(sys='sys-gl-ht',plat=f'gl-{k}',**C(MAN,'Glidewell HT Drivers'),
        extraSrc=[C(CAT,'Glidewell HT™ Prosthetic Driver - 30 mm 70-1190-PRC0056'),C(MAN,'The Glidewell HT Implant Prosthetic Drivers feature a popular connection widely used in')],
        note='Restorative Manual p.9 driver chart: items 1-4 are the HT Prosthetic Drivers 18/24/30/38 mm (PRC0054-0057), labelled "Glidewell HT Drivers / Unigrip"; read on the rendered page. The product catalog lists only the 18 mm and 30 mm versions. One driver for all HT platforms.') for k,*_ in PLAT],
  note='Torque (manual p.8): titanium abutment screw 15 Ncm on Ø3.0, 35 Ncm on Ø3.5-7.0. Not the .050" hex driver, which is for Glidewell IH.')
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/86-glidewell.json','w'),indent=1,ensure_ascii=False)
print(len(platforms),len(instruments))
