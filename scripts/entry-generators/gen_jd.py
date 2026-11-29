# JDentalCare (JD) entries, Stage 2 group 1. Quotes are copied from the catalog text by locating each article code;
# build-data re-checks every quote and article number against the page.
import json,re
SRC={x['id']:x for x in json.load(open('data/entries/sources.json'))}
_pc={}
def pages(src):
    if src not in _pc:
        t=open(SRC[src]['textFile']).read(); p=re.split(r'=====\[PAGE (\d+)\]=====',t)
        _pc[src]=[(int(p[i]),p[i+1]) for i in range(1,len(p),2)]
    return _pc[src]
STOP=re.compile(r'\s+(Torque|recommended|\d+ ?Ncm|\*)\b.*$')
def line(src,code):
    for pg,tx in pages(src):
        for l in tx.split('\n'):
            l2=re.sub(r'\s+',' ',l.strip())
            if re.match(re.escape(code)+r'[.:]?\s',l2):
                return pg,STOP.sub('',l2).strip()
    raise SystemExit(f'{code} not found in {src}')
def find(src,s):
    for pg,tx in pages(src):
        if s in re.sub(r'\s+',' ',tx): return pg
    raise SystemExit(f'"{s}" not found in {src}')
M='JDentalCare (JD)'
NA,PT,ICT='src-jd-nasal','src-jd-pterygo','src-jd-iconplust'
EP,EV,ES,ES3,IC,ICP,IUS,NX,OC='src-jd-evoplus-us','src-jd-evo','src-jd-evos','src-jd-evos325-us','src-jd-icon-us','src-jd-iconplus-us','src-jd-iconultras','src-jd-nex','src-jd-octa'
def C(src,q,**kw): return dict(src=src,page=find(src,q),quote=q,**kw)
conns=[
 dict(id='conn-jd-evo',name='JD internal hexagon (JDEvolution, JDEvolution Plus)',type='internal-hex',
      claim=C(EP,'hexagonal connection',extraSrc=[C(EV,'Dual system conical connection')],
        note='Catalog cover: "hexagonal connection". The JDEvolution catalog also says "Dual system conical connection internal hexagonal". Abutment interface 3.4 mm for all diameters (spec table).')),
 dict(id='conn-jd-evos',name='JD internal hexagon, narrow (JDEvolution S)',type='internal-hex',
      claim=C(ES3,'hexagonal connection',note='Abutment interface 3.0 mm (spec table), different from JDEvolution / JDEvolution Plus (3.4 mm).')),
 dict(id='conn-jd-icon',name='JD conical with hexagon (JDIcon)',type='conical-hex',
      claim=C(IC,'The hexagonal interlocking provides a choice of six different abutment positions',extraSrc=[C(IC,'The internal conical connection also allows for platform shifting.')])),
 dict(id='conn-jd-iconplus',name='JD Morse taper (JDIcon Plus)',type='conical',
      claim=C(ICP,'MORSE TAPER CONNECTION',note='JD calls it a frictional Morse taper connection. The catalog does not describe the anti-rotation feature; engaging parts exist.')),
 dict(id='conn-jd-iconultras',name='JD conical, 2.75 mm (JDIcon Ultra S)',type='conical',
      claim=C(IUS,'is a two-piece implant with 2.75mm diameter and internal conical connection.')),
 dict(id='conn-jd-nex',name='JD 16° conical (JDNeX)',type='conical',claim=C(NX,'16° Conical Connection')),
 dict(id='conn-jd-octa',name='JD internal octagon (JDOcta)',type='octagon',
      claim=C(OC,'octagon for anti-rotation',extraSrc=[C(OC,'and 8° internal taper')],note='Tissue-level, RN and WN platforms, similar in concept to Straumann synOcta. No document found that says JDOcta and Straumann parts are interchangeable.')),
]
def D(src,code):
    pg,q=line(src,code); m=re.search(r'Ø ?([0-9.,]+)',q); return dict(mm=m.group(1).replace(',','.'),src=src,page=pg,quote=q)
def P(pid,label,claim,diams): return dict(id=pid,label=label,claim=claim,implantDiameters=diams)
S1='Single platform for all diameters'
systems=[
 dict(id='sys-jd-evoplus',manufacturer=M,line='JDEvolution Plus (also JDNasal, JDPterygo Ø4.0)',productStatus='current',level='bone-level',connectionId='conn-jd-evo',
   claims=[C(NA,'JDNasal connection is compatible with JDEvolution Plus implant line, so please refer to JDEvolution Plus catalogue',note='JD says JDNasal uses the JDEvolution Plus parts.'),
           C(PT,'JDPterygo Ø 4mm connection is compatible with JDEvolution Plus, so please refer to JDEvolution Plus catalogue',note='JD says JDPterygo Ø4.0 uses the JDEvolution Plus parts.'),
           C(EP,'The JDEvolution Plus dental implants are available in the diameters and lengths shown in the following table',note='Current US catalog REV.04 (2026). Shares the internal-hex connection type and 3.4 mm interface with JDEvolution, but uses its own screws, drivers and part codes.')],
   notes='One prosthetic connection for every diameter (abutment interface 3.4 mm). Also the JDEvolution Plus T variant (Ø 4.0).',
   platforms=[P('jd-evoplus',f'{S1} (JDEvolution Plus, 3.4 mm interface)',C(EP,'Single prosthetic connection for all diameters'),[D(EP,c) for c in ['EV37080','EV40080','EV43080','EV50080','EV60080']])]),
 dict(id='sys-jd-evo',manufacturer=M,line='JDEvolution',productStatus='current',level='bone-level',connectionId='conn-jd-evo',
   claims=[C(EV,'The JDEvolution dental implants are available in the diameters and lengths shown in the following table',note='Current EN catalog REV.41 (2026).')],
   notes='Same connection as JDEvolution Plus, but the JDEvolution Plus catalog gives its parts their own codes, so parts are listed per line.',
   platforms=[P('jd-evo',f'{S1} (JDEvolution hex, 3.4 mm interface)',C(EV,'Single prosthetic connection for',note='The sentence continues "all diameters" in the next text column.'),[])]),
 dict(id='sys-jd-evos',manufacturer=M,line='JDEvolution S (Ø 3.2 / 3.25; also JDPterygo Ø3.3)',productStatus='current',level='bone-level',connectionId='conn-jd-evos',
   claims=[C(ES3,'Single prosthetic connection to make the stock management easier.',note='Current US catalog REV.01 (2026) names the diameter 3.25; the EN catalog names the same codes Ø 3.2.'),
           C(PT,'JDPterygo Ø 3.3mm connection is compatible with JDEvolution S, so please refer to JDEvolution S catalogue',note='JD says JDPterygo Ø3.3 uses the JDEvolution S parts. The same catalogue\'s spec table lists a 3.4 mm interface for Ø3.3; Max (2026-11-29) says that is a copy error from the Ø4.0 row and Ø3.3 takes JDEvolution S parts (3.0 mm interface). See CONFLICTS C-12.')],
   notes='Narrow implant with its own connection (abutment interface 3.0 mm); its parts are not the JDEvolution / Plus parts.',
   platforms=[P('jd-evos','Narrow platform (JDEvolution S, 3.0 mm interface)',C(ES3,'Ø 3.25 3.2 3.0',note='Spec row: implant Ø 3.25, platform Ø 3.2, abutment interface 3.0.',extraSrc=[C(ES,'Ø 3,2 8, 10, 11.5, 13, 15 2.8 3.2 3.0')]),[D(ES3,'EV32080')])]),
 dict(id='sys-jd-icon',manufacturer=M,line='JDIcon',productStatus='current',level='bone-level',connectionId='conn-jd-icon',
   claims=[C(IC,'The JDIcon dental implants are available in the diameters and lengths shown in the following table',note='Current US catalog REV.01 (2026).')],
   platforms=[P('jd-icon',f'{S1} (JDIcon)',C(IC,'Single prosthetic connection'),[D(IC,c) for c in ['IC39100','IC43100','IC50100']])]),
 dict(id='sys-jd-iconplus',manufacturer=M,line='JDIcon Plus (also JDIcon Plus T)',productStatus='current',level='bone-level',connectionId='conn-jd-iconplus',
   claims=[C(ICT,'Note: All the prosthetic components are the same as JDIcon Plus implant line',note='JDIcon Plus T catalogue: JDIcon Plus T uses the JDIcon Plus parts.'),
           C(ICP,'The JDIcon Plus dental implants are available in the diameters and lengths shown in the following table',note='US catalog REV.00 (2025).')],
   notes='Different abutment interface from JDIcon; the JDIcon Plus catalog gives its parts their own codes ("." suffix), so JDIcon parts are not listed here.',
   platforms=[P('jd-iconplus',f'{S1} (JDIcon Plus)',C(ICP,'Single prosthetic connection to make the stock management easier'),[D(ICP,c) for c in ['IC37080.','IC43080.','IC50080.']])]),
 dict(id='sys-jd-iconultras',manufacturer=M,line='JDIcon Ultra S (Ø 2.75)',productStatus='current',level='bone-level',connectionId='conn-jd-iconultras',
   claims=[C(IUS,'The JDIcon Ultra S dental implants are availa',note='EN catalog REV.31 (2026).')],
   platforms=[P('jd-iconultras','2.75 mm (JDIcon Ultra S)',C(IUS,'Ø 2,75 8, 10, 11.5, 13, 15 2.0 2.75 2.3',note='Spec row: implant Ø 2.75, platform Ø 2.75, abutment interface 2.3.'),[D(IUS,'IC27080')])]),
 dict(id='sys-jd-nex',manufacturer=M,line='JDNeX',productStatus='current',level='bone-level',connectionId='conn-jd-nex',
   claims=[C(NX,'eXtend your possibilities',note='EN catalog REV.05 (2026).')],
   platforms=[P('jd-nex','Single platform Ø 3.0 (JDNeX)',C(NX,'Single prosthetic platform Ø3.0 mm across'),[D(NX,c) for c in ['NE35080','NE37080','NE40080','NE43080','NE50080']])]),
 dict(id='sys-jd-octa',manufacturer=M,line='JDOcta',productStatus='current',level='tissue-level',connectionId='conn-jd-octa',
   claims=[C(OC,'JDOcta dental implant is designed for the one-stage surgery',note='EN catalog REV.06 (2026).')],
   platforms=[P('jd-octa-rn','RN (JDOcta)',C(OC,'OC37080 JDOcta RN Ø 3.7 L 8'),[D(OC,'OC37080'),D(OC,'OC43080')]),
              P('jd-octa-wn','WN (JDOcta)',C(OC,'OC50080 JDOcta WN Ø 5.0 L 8'),[D(OC,'OC50080')])]),
]
SYSP={EP:('sys-jd-evoplus','jd-evoplus'),EV:('sys-jd-evo','jd-evo'),ES3:('sys-jd-evos','jd-evos'),ES:('sys-jd-evos','jd-evos'),IC:('sys-jd-icon','jd-icon'),
      ICP:('sys-jd-iconplus','jd-iconplus'),IUS:('sys-jd-iconultras','jd-iconultras'),NX:('sys-jd-nex','jd-nex')}
CONNOF={'sys-jd-evoplus':'conn-jd-evo','sys-jd-evo':'conn-jd-evo','sys-jd-evos':'conn-jd-evos','sys-jd-icon':'conn-jd-icon','sys-jd-iconplus':'conn-jd-iconplus','sys-jd-iconultras':'conn-jd-iconultras','sys-jd-nex':'conn-jd-nex','sys-jd-octa':'conn-jd-octa'}
instruments=[]
def I(iid,kind,name,arts,uses,note=None,extra=None):
    """uses: list of (src, code-to-quote, sys,plat override or None)"""
    fits=[]; byplat={}
    for src,code,sp in uses:
        pg,q=line(src,code); s,p=sp or SYSP[src]
        if (s,p) in byplat:  # same platform again: add as extra evidence, one claim per platform
            byplat[(s,p)].setdefault('extraSrc',[]).append(dict(src=src,page=pg,quote=q)); continue
        f=dict(sys=s,plat=p,src=src,page=pg,section=None,quote=q); byplat[(s,p)]=f
        x=[e for e in (extra or {}).get(src,[])]
        if x: f['extraSrc']=x
        if src in (EV,ES,IC,ICP,IUS,ES3) and kind=='driver' and 'JD' not in q: f['note']=f'Listed under "Implant and Prosthetic Drivers" in the {SRC[src]["title"]}; the row itself does not repeat the line name.'
        fits.append(f)
    conns=sorted({CONNOF[f['sys']] for f in fits})
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=M,articleNumbers=arts,fitsConnectionIds=conns,fits=fits,note=note))
# JDEvolution and JDEvolution Plus are separate lines: the Plus catalog prints its own codes with a ":" suffix
# (audit 2026-11-29), so their parts are entered separately and never shared.
I('inst-jd-evo-scanbody','scan-body','ScanBody Engaging (JDEvolution)',['EVSBCEC'],[(EV,'EVSBCEC',None)])
I('inst-jd-evo-scanpost','scan-body','ScanPost (JDEvolution)',['EVSCPC'],[(EV,'EVSCPC',None)])
I('inst-jd-evo-replica-cadcam','analog','Implant Replica CAD CAM New (JDEvolution, printed model)',['EVANCN'],[(EV,'EVANCN',None)],note='JD calls it the CAD CAM replica; the plain Implant Replica EVAN is for stone models.')
I('inst-jd-evo-replica','analog','Implant Replica (JDEvolution)',['EVAN'],[(EV,'EVAN',None)])
PLUS='The JDEvolution Plus catalog prints this code with a ":" suffix; JD uses the suffix to mark a different product from the JDEvolution code without it.'
I('inst-jd-evoplus-scanbody','scan-body','ScanBody Engaging (JDEvolution Plus)',['EVSBCEC:'],[(EP,'EVSBCEC:',None)],note=PLUS)
I('inst-jd-evoplus-scanpost','scan-body','ScanPost (JDEvolution Plus)',['EVSCPC:'],[(EP,'EVSCPC:',None)],note=PLUS)
I('inst-jd-evoplus-replica-cadcam','analog','Implant Replica CAD CAM New (JDEvolution Plus, printed model)',['EVANCN:'],[(EP,'EVANCN:',None)],note=PLUS)
I('inst-jd-evoplus-replica','analog','Implant Replica (JDEvolution Plus)',['EVAN:'],[(EP,'EVAN:',None)],note=PLUS)
I('inst-jd-evoplus-interface','ti-base','Interface Engaging / Non Engaging (JDEvolution Plus)',['EVINTEC:','EVINTNEC:'],[(EP,'EVINTEC:',None),(EP,'EVINTNEC:',None)],note='JD calls its ti-base an "Interface" in this catalog. '+PLUS)
I('inst-jd-evo-interface','ti-base','Interface Engaging / Non Engaging (JDEvolution)',['70286C','70550C'],[(EV,'70286C',None),(EV,'70550C',None)])
evtib=['EVTIBC','EVTIBNEC','EVTIB15C','EVTIB15NEC','EVTIB30C','EVTIB30NEC']
I('inst-jd-evo-tibase','ti-base','TiBase Engaging / Non Engaging Ø4.25 (JDEvolution)',evtib,[(EV,'EVTIBC',None),(EV,'EVTIBNEC',None)],note='Gingiva heights 0.5 / 1.5 / 3.0 mm.')
# shared prosthetic driver EVSDPF* across lines
drv=['EVSDPF15','EVSDPF20','EVSDPF25','EVSDPF35','EVSDPF60']
I('inst-jd-evsdpf','driver','Prosthetic Driver for JDTorque (EVSDPF, L 15-60)',drv,[(EV,'EVSDPF20',None),(ES3,'EVSDPF20',None),(IC,'EVSDPF20',None),(ICP,'EVSDPF20',None),(IUS,'EVSDPF20',None)],
  note='The same EVSDPF driver codes are listed in the JDEvolution, JDEvolution S, JDIcon, JDIcon Plus and JDIcon Ultra S catalogs. JDEvolution Plus has its own ":" codes and JDNeX its own NESDPF drivers.')
I('inst-jd-evoplus-evsdpf','driver','Prosthetic Driver for JDTorque (EVSDPF:, JDEvolution Plus)',['EVSDPF15:','EVSDPF20:','EVSDPF25:','EVSDPF35:','EVSDPF60:'],[(EP,'EVSDPF20:',None)],note=PLUS)
# JDEvolution S
estib=['ESTIBC','ESTIBNEC','ESTIB15C','ESTIB15NEC','ESTIB30C','ESTIB30NEC']; estibl=['ESTIBNC','ESTIBNENC','ESTIB15NC','ESTIB15NENC','ESTIB30NC','ESTIB30NENC']
I('inst-jd-evos-scanbody','scan-body','ScanBody Engaging (JDEvolution S)',['ESSBCEC'],[(ES3,'ESSBCEC',None)],extra={ES3:[dict(src=ES,page=line(ES,'ESSBCEC')[0],quote=line(ES,'ESSBCEC')[1])]})
I('inst-jd-evos-tibase','ti-base','TiBase Engaging / Non Engaging Ø4.25 (JDEvolution S)',estib,[(ES3,'ESTIBC',None),(ES3,'ESTIBNEC',None)],note='Gingiva heights 0.5 / 1.5 / 3.0 mm.')
I('inst-jd-evos-tibase-long','ti-base','TiBase Long Engaging / Non Engaging Ø3.5 (JDEvolution S)',estibl,[(ES3,'ESTIBNC',None),(ES3,'ESTIBNENC',None)])
I('inst-jd-evos-replica-cadcam','analog','Implant Replica CAD CAM New (JDEvolution S, printed model)',['ESANCN'],[(ES3,'ESANCN',None)])
I('inst-jd-evos-replica','analog','Implant Replica (JDEvolution S)',['ESAN'],[(ES3,'ESAN',None)])
# JDIcon / JDIcon Plus shared codes
# JDIcon and JDIcon Plus have different interfaces (3.4 vs 3.1) and the Plus catalog prints "." codes: separate parts (audit 2026-11-29).
PLUSI='The JDIcon Plus catalog prints this code with a "." suffix; JD uses the suffix to mark a different product from the JDIcon code without it.'
I('inst-jd-icon-scanbody','scan-body','ScanBody Engaging (JDIcon)',['ICSBCEC'],[(IC,'ICSBCEC',None)])
I('inst-jd-iconplus-scanbody','scan-body','ScanBody Engaging (JDIcon Plus)',['ICSBCEC.'],[(ICP,'ICSBCEC.',None)],note=PLUSI)
ictib=['ICTIBC','ICTIBNEC','ICTIB15C','ICTIB15NEC','ICTIB30C','ICTIB30NEC']
I('inst-jd-icon-tibase','ti-base','TiBase Engaging / Non Engaging Ø4.5 (JDIcon)',ictib,[(IC,'ICTIBC',None),(IC,'ICTIBNEC',None)])
I('inst-jd-iconplus-tibase','ti-base','TiBase Engaging / Non Engaging Ø4.25 (JDIcon Plus)',[c+'.' for c in ictib],[(ICP,'ICTIBC.',None),(ICP,'ICTIBNEC.',None)],note=PLUSI)
ictibl=['ICTIBNC','ICTIBNENC','ICTIB15NC','ICTIB15NENC','ICTIB30NC','ICTIB30NENC','ICTIB40NC','ICTIB40NENC']
I('inst-jd-iconplus-tibase-long','ti-base','TiBase Long Engaging / Non Engaging Ø4.4 (JDIcon Plus)',[c+'.' for c in ictibl],[(ICP,'ICTIBNC.',None),(ICP,'ICTIBNENC.',None)])
icex=['ICEXTIBC','ICEXTIBNEC','ICEXTIB15C','ICEXTIB15NEC','ICEXTIB30C','ICEXTIB30NEC']
I('inst-jd-iconplus-tibase-extra','ti-base','TiBase Extra Engaging / Non Engaging (JDIcon Plus)',[c+'.' for c in icex],[(ICP,'ICEXTIBC.',None),(ICP,'ICEXTIBNEC.',None)])
I('inst-jd-icon-interface','ti-base','Interface Engaging / Non Engaging (JDIcon)',['ICINTEC','ICINTNEC'],[(IC,'ICINTEC',None),(IC,'ICINTNEC',None)])
I('inst-jd-icon-replica-cadcam','analog','Implant Replica CAD CAM New (JDIcon, printed model)',['ICANCN'],[(IC,'ICANCN',None)])
I('inst-jd-iconplus-replica-cadcam','analog','Implant Replica CAD CAM (JDIcon Plus, printed model)',['ICANC.'],[(ICP,'ICANC.',None)])
I('inst-jd-icon-replica','analog','Implant Replica (JDIcon)',['ICAN'],[(IC,'ICAN',None)])
# JDIcon Ultra S
I('inst-jd-ius-scanbody','scan-body','ScanBody Engaging (JDIcon Ultra S)',['ISSBCEC'],[(IUS,'ISSBCEC',None)])
I('inst-jd-ius-tibase','ti-base','TiBase Engaging (JDIcon Ultra S)',['ISTIBC','ISTIBNC','ISTIB15NC','ISTIB30NC'],[(IUS,'ISTIBC',None),(IUS,'ISTIBNC',None)],note='Includes the TiBase Long versions (Ø3.5, C 7.7). Only engaging versions are listed.')
I('inst-jd-ius-replica-cadcam','analog','Implant Replica CAD CAM New (JDIcon Ultra S, printed model)',['ISANCN'],[(IUS,'ISANCN',None)])
I('inst-jd-ius-replica','analog','Implant Replica (JDIcon Ultra S)',['ISAN'],[(IUS,'ISAN',None)])
# JDNeX
I('inst-jd-nex-scanbody','scan-body','ScanBody Engaging (JDNeX)',['NESBCEC'],[(NX,'NESBCEC',None)])
I('inst-jd-nex-tibase','ti-base','TiBase Engaging / Non Engaging Ø4.25 (JDNeX)',['NETIBC','NETIBNEC','NETIB15C','NETIB15NEC','NETIB30C','NETIB30NEC'],[(NX,'NETIBC',None),(NX,'NETIBNEC',None)])
I('inst-jd-nex-tibase-new','ti-base','TiBase New Engaging / Non Engaging Ø4.4 (JDNeX)',['NETIBNC','NETIBNENC','NETIB15NC','NETIB15NENC','NETIB20NC','NETIB20NENC','NETIB30NC','NETIB30NENC','NETIB40NC','NETIB40NENC'],[(NX,'NETIBNC',None),(NX,'NETIBNENC',None)])
I('inst-jd-nex-replica-cadcam','analog','Implant Replica CAD CAM (JDNeX, printed model)',['NEANC'],[(NX,'NEANC',None)])
I('inst-jd-nex-replica','analog','Implant Replica (JDNeX)',['NEAN'],[(NX,'NEAN',None)])
I('inst-jd-nex-driver','driver','Prosthetic Driver for JDTorque (NESDPF, JDNeX)',['NESDPF20','NESDPF25','NESDPF35'],[(NX,'NESDPF20',None)])
# JDOcta
I('inst-jd-octa-rn-tibase','ti-base','TiBase Engaging RN (JDOcta)',['OCTIBC'],[(OC,'OCTIBC',('sys-jd-octa','jd-octa-rn'))])
I('inst-jd-octa-wn-tibase','ti-base','TiBase Engaging WN (JDOcta)',['OCTIBWC'],[(OC,'OCTIBWC',('sys-jd-octa','jd-octa-wn'))])
I('inst-jd-octa-rn-replica','analog','Implant Replica RN (JDOcta)',['OCAN'],[(OC,'OCAN',('sys-jd-octa','jd-octa-rn'))])
I('inst-jd-octa-wn-replica','analog','Implant Replica WN (JDOcta)',['OCANW'],[(OC,'OCANW',('sys-jd-octa','jd-octa-wn'))])
I('inst-jd-octa-driver','driver','Prosthetic Driver for JDTorque (OCSDPF, JDOcta)',['OCSDPF20','OCSDPF25'],[(OC,'OCSDPF20',('sys-jd-octa','jd-octa-rn')),(OC,'OCSDPF20',('sys-jd-octa','jd-octa-wn'))],
  note='The catalog lists the driver for JDOcta without saying RN or WN; shown for both.')
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/50-jd.json','w'),indent=1,ensure_ascii=False)
print(len(systems),'systems',len(instruments),'instruments')
