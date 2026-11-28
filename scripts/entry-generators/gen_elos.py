import json
ELOS='src-elos-overview'
rows=[('sys-stmn-blx','rb','PMA-SBX45-1','4.5 RB PMA-SBX45-1','Straumann BLX RB','Elos row is labeled "4.5 RB".'),
      ('sys-stmn-blx','wb','PMA-SBX65-1','6.5 WB PMA-SBX65-1','Straumann BLX WB','Elos row is labeled "6.5 WB".'),
      ('sys-stmn-tlx','nt','PMA-STX35-1','NT - PMA-STX35-1','Straumann TLX NT',None),
      ('sys-stmn-tlx','rt','PMA-STX48-1','RT - SB-STX35-1 PMA-STX48-1','Straumann TLX RT',None),
      ('sys-stmn-tlx','wt','PMA-STX65-1','WT - PMA-STX65-1','Straumann TLX WT',None),
      ('sys-zv-certain','certain-34','PMA-BCE34-1','3.4 - SB-BCE34-1 PMA-BCE34-1','Certain 3.4 mm',None),
      ('sys-zv-certain','certain-41','PMA-BCE41-1','4.1 PMA-BCE41-1','Certain 4.1 mm',None),
      ('sys-zv-certain','certain-50','PMA-BCE50-1','5.0 - SB-BCE41-1 PMA-BCE50-1','Certain 5.0 mm',None),
      ('sys-zv-certain','certain-60','PMA-BCE60-1','6.0 PMA-BCE60-1','Certain 6.0 mm',None),
      ('sys-zv-exhex','exhex-34','PMA-BEH34-1','3.4 IO 7A-A PMA-BEH34-1','ZimVie External Hex 3.4 mm',None),
      ('sys-zv-exhex','exhex-41','PMA-BEH41-1','4.1 PMA-BEH41-1','ZimVie External Hex 4.1 mm',None),
      ('sys-zv-exhex','exhex-50','PMA-BEH50-1','5.0 IO 7A-B PMA-BEH50-1','ZimVie External Hex 5.0 mm',None),
      ('sys-zv-exhex','exhex-60','PMA-BEH60-1','6.0 PMA-BEH60-1','ZimVie External Hex 6.0 mm',None)]
single='Only source is the Elos (RoW) product overview; a second, independent source is needed for a cross-manufacturer claim. US availability not stated.'
inst=[]
for sys,plat,art,q,lab,extra in rows:
    inst.append(dict(id=f'inst-elos-{plat if not plat.startswith(("rb","wb","nt","rt","wt")) else "stmn-"+plat}-analog'.lower(),kind='analog',
      name=f'Elos Accurate® Print Model Analog {art} ({lab})',manufacturer='Elos Medtech',articleNumbers=[art],fitsConnectionIds=[],
      fits=[dict(sys=sys,plat=plat,src=ELOS,page=1,section=None,quote=q,rel='third-party',ready=False,note=single+(' '+extra if extra else ''))],
      note='Column heading in the Elos overview: "Print Model Analog" (PMA).'))
inst.append(dict(id='inst-elos-certain-34-scanbody22',kind='scan-body',name='Elos ScanBody22™ SB-BCE34-1 (Certain 3.4 mm)',manufacturer='Elos Medtech',articleNumbers=['SB-BCE34-1'],fitsConnectionIds=[],
   fits=[dict(sys='sys-zv-certain',plat='certain-34',src=ELOS,page=1,section=None,quote='3.4 - SB-BCE34-1 PMA-BCE34-1',rel='third-party',ready=False,note=single)],
   note='Column heading in the Elos overview: "Scan Body22". For the other Certain platforms, the overview prints SB-BCE41-1 in a merged cell, so which platforms it covers is unclear (see TODO-FOR-MAX).'))
json.dump(dict(instruments=inst),open('/home/user/implantmatch/data/entries/40-elos-thirdparty.json','w'),indent=1,ensure_ascii=False)
print([i['id'] for i in inst])
