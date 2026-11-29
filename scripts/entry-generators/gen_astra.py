# Astra Tech Implant System EV entries (Dentsply Sirona), Stage 2 group 2, plus DS PrimeTaper EV and DS OmniTaper EV,
# which the EV Prosthetics catalog (src-g2-at-01, 32672075-USX-2402) covers with the same EV connection parts.
# The connection sizes are XS / S / M / L / XL. The diameter-to-size chart (catalog p.4; same chart in the US surgical
# catalog p.4 and the prosthetic manual p.4) prints the sizes as image badges, so it was read on the rendered page.
# The same implant diameter maps to different sizes in different lines (Ø5.4 is L in PrimeTaper, XL in Astra Tech EV),
# so each line is its own system. Profile EV (own prosthetics) and OsseoSpeed TX (no registered source with its
# digital parts) are not entered.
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
            p=re.split(r'=====\[PAGE (\d+)\]=====',t)
            for i in range(1,len(p),2): k=int(p[i]); out[k]=(out[k]+' ¦ ' if k in out else '')+norm(p[i+1])
        _pc[src]=out
    return _pc[src]
def find(src,s):
    n=norm(s); assert len(n.split(' '))<25,f'quote too long: {s}'
    for pg,tx in sorted(pages(src).items()):
        if n in tx: return pg
    raise SystemExit(f'"{s}" not found in {src}')
def C(src,q,**kw):
    d=dict(src=src,page=find(src,q),quote=q,**kw)
    if d.get('section'): assert norm(d['section']) in pages(src)[d['page']],d['section']
    return d
A1,A2,A3='src-g2-at-01','src-g2-at-02','src-g2-at-03'
M='Dentsply Sirona'
SZ=['xs','s','m','l','xl']
ROW={'ev':'Astra Tech Implant EV Ø3.0 mm Ø3.6 mm Ø4.2 mm Ø4.8 mm Ø5.4 mm',
     'pt':'PrimeTaper EV Implant Ø3.0 mm Ø3.6 mm Ø4.2 mm Ø4.8 mm Ø5.4 mm',
     'ot':'OmniTaper EV Implant Ø3.0 mm Ø3.4 mm Ø3.8 mm Ø4.5 mm Ø5.5 mm'}
MAP={'ev':{'xs':['3.0'],'s':['3.6'],'m':['4.2'],'l':['4.8'],'xl':['5.4']},
     'pt':{'xs':['3.0'],'s':['3.6'],'m':['4.2'],'l':['4.8','5.4']},
     'ot':{'xs':['3.0'],'s':['3.4'],'m':['3.8'],'l':['4.5'],'xl':['5.5']}}
NAME={'ev':'Astra Tech Implant EV','pt':'DS PrimeTaper EV','ot':'DS OmniTaper EV'}
conns=[dict(id='conn-at-ev',name='EV connection (Astra Tech Implant System EV, DS PrimeTaper EV, DS OmniTaper EV)',type='conical',
  claim=C(A1,'Implant-abutment connection—EV connection',extraSrc=[C(A3,'prosthetic procedures on implants with the EV connection')],
    note='One EV connection in five sizes (XS, S, M, L, XL). Abutments seat one-position-only (Atlantis), in six indexed positions, or non-indexed; the catalog does not call the index a hex.'))]
def platforms(line):
    out=[]
    for k,mms in MAP[line].items():
        note=(f'Connection size compatibility chart, {NAME[line]} row. The size badges are images, so the row was read on the rendered page: '
              +', '.join(f'Ø{m} = {s.upper()}' for s,ms in MAP[line].items() for m in ms)+'.')
        ex=[C(A3,ROW[line])]
        if line=='pt' and k=='l': ex.append(C(A1,'XL is not applicable for PrimeTaper EV Implant'))
        out.append(dict(id=f'at-{line}-{k}',label=f'{k.upper()} connection ({NAME[line]} Ø'+' / Ø'.join(mms)+')',
          claim=C(A1,ROW[line],note=note,extraSrc=ex),
          implantDiameters=[dict(mm=m,src=A1,page=find(A1,ROW[line]),quote=ROW[line]) for m in mms]))
    return out
systems=[
 dict(id='sys-at-ev',manufacturer=M,line='Astra Tech Implant System EV',productStatus='current',level='bone-level',connectionId='conn-at-ev',
   claims=[C(A1,'Astra Tech Implant System® EV',note='EV Prosthetics product catalog 32672075-USX-2402 (2024). A newer 2502 edition exists only on a distributor site and is not used.'),
           C(A2,'The color coding makes it easy to identify the correct connection and to select the right prosthetic components.',note='US surgical catalog 32672393-US-2410: the color-coding chart (images) gives Ø3.0 XS, Ø3.6 S, Ø4.2 M, Ø4.8 L, Ø5.4 XL, matching the prosthetic catalog. The Ø4.2 C and Ø4.8 C (conical body) implants keep the 4.2 / 4.8 connection.')],
   notes='Pick the part by connection size (XS/S/M/L/XL, color coded on the implant label), not by implant diameter.',
   platforms=platforms('ev')),
 dict(id='sys-at-pt',manufacturer=M,line='DS PrimeTaper EV',productStatus='current',level='bone-level',connectionId='conn-at-ev',
   claims=[C(A1,'DS PrimeTaper® Implant System',note='Covered by the same EV Prosthetics catalog. PrimeTaper has no XL: its Ø5.4 implant uses the L connection, and catalog XL parts are marked "Not applicable for PrimeTaper EV Implant".')],
   notes='Ø4.8 and Ø5.4 PrimeTaper implants both use the L connection.',platforms=platforms('pt')),
 dict(id='sys-at-ot',manufacturer=M,line='DS OmniTaper EV',productStatus='current',level='bone-level',connectionId='conn-at-ev',
   claims=[C(A1,'DS OmniTaper™ Implant System',note='Covered by the same EV Prosthetics catalog. OmniTaper diameters differ from Astra Tech EV (Ø3.4 = S, Ø3.8 = M, Ø4.5 = L, Ø5.5 = XL).')],
   notes='OmniTaper implants come with a pre-mounted TempBase; the digital parts below are the common EV connection parts.',platforms=platforms('ot')),
]
instruments=[]
def I(iid,kind,name,arts,fits,note=None,man=M):
    for f in fits:
        if f.get('checkArticles') is False: continue
        tx=pages(f['src'])[f['page']]
        for a in arts: assert a in tx,(iid,a,f['page'])
    instruments.append(dict(id=iid,kind=kind,name=name,manufacturer=man,articleNumbers=arts,fitsConnectionIds=['conn-at-ev'],fits=fits,note=note))
def fits(k,q,**kw):
    return [dict(sys=f'sys-at-{l}',plat=f'at-{l}-{k}',**C(A1,q,**kw)) for l in ['ev','pt','ot'] if k in MAP[l]]
IDX='Catalog index line (the product table on the cited page lists the five sizes as image badges; columns read on the rendered page).'
for i,k in enumerate(SZ):
    K=k.upper(); n=i+1
    I(f'inst-at-ioflo-{k}','scan-body',f'Atlantis IO FLO IO P-0{n} ({K}), intraoral scan body',[str(35243+i)],
      fits(k,f'{35243+i} Atlantis IO FLO IO P-0{n} ({K})',note=IDX,extraSrc=[C(A1,'Atlantis IO FLO is a scan body used for')]),
      note='Implant-level scan body for intraoral scans; enables designs onto the TitaniumBase (TitaniumBase library for 3Shape/Exocad). Instruments: Hex Driver.'+(' Not applicable for PrimeTaper.' if k=='xl' else ''))
    I(f'inst-at-flo-{k}','scan-body',f'Atlantis FLO P-0{n} ({K}), lab (model) scan body',[str(34593+i)],
      fits(k,f'{34593+i} Atlantis FLO P-0{n} ({K})',note=IDX),
      note='Implant-level scan body for model scanning in the lab. Instrument: Atlantis FLO screwdriver 34601.'+(' Not applicable for PrimeTaper.' if k=='xl' else ''))
    tb=[str(68012081+j) for j in ([0,1],[2,3],[7,8],[9,10],[11,12])[i]]
    I(f'inst-at-tibase-{k}','ti-base',f'TitaniumBase EV ({K}), 1 mm / 2 mm collar',tb,
      fits(k,f'{tb[0]} TitaniumBase EV ({K}) 1mm',note=IDX+' The TitaniumBase table on p.31 was also read on the rendered page.',extraSrc=[C(A1,'TitaniumBase is used in the digital workflow as a base for customized ceramic restorations.')]),
      note='Six-position indexed; includes the color-coded Abutment Screw EV. Screw-retained use limited to single teeth.'+(' Not applicable for PrimeTaper.' if k=='xl' else ''))
    I(f'inst-at-pma-{k}','analog',f'Printed Model Analog – Implant level ({K}) (Elos Accurate PMA-ATE{["30","36","42","48","54"][i]}-1)',[str(68020083+i)],
      fits(k,f'{68020083+i} PMA – Implant level ({K})',note=IDX,extraSrc=[C(A1,f'PMA PMA-ATE30-1 PMA-ATE36-1 PMA-ATE42-1 PMA-ATE48-1 PMA-ATE54-1')]),
      note='Elos Accurate analog for in-house 3D-printed models, sold by Dentsply Sirona under its own order number. Elos insertion tools: plier 68020141, pin 68020142, screw 68020143.'+(' Not applicable for PrimeTaper.' if k=='xl' else ''))
HD=['25771','25772','68015207','68015205','68015206']
I('inst-at-hexdriver','driver','Hex Driver (manual 20 / 31 mm; machine 20 / 24 / 35 mm)',HD,
  [dict(sys=f'sys-at-{l}',plat=f'at-{l}-{k}',**C(A1,'The hex driver is used for tightening screws, surgical and restorative components.',
     extraSrc=[C(A1,'Hex Driver and scanbody')],note='TitaniumBase EV table: "Instruments needed: Hex Driver and scanbody". One hex driver for all EV sizes.'))
   for l in ['ev','pt','ot'] for k in MAP[l]],
  note='Manual 25771 (20 mm), 25772 (31 mm); 68015207 / 68015205 / 68015206 (20 / 24 / 35 mm). Final abutments 25 Ncm (prosthetic manual).')
json.dump(dict(connections=conns,systems=systems,instruments=instruments),open('data/entries/84-astra-ev.json','w'),indent=1,ensure_ascii=False)
print('systems',len(systems),'platforms',sum(len(s['platforms']) for s in systems),'instruments',len(instruments))
