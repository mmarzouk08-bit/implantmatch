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
   note='Column heading in the Elos overview: "Scan Body22". For 4.1, 5.0 and 6.0 the overview merged cell lists SB-BCE41-1 (entered separately).'))

merged='Read from the rendered page: this Elos cell is merged across {rows}. '
def E(iid,kind,name,art,fits,note):
    inst.append(dict(id=iid,kind=kind,name=name,manufacturer='Elos Medtech',articleNumbers=[art],fitsConnectionIds=[],fits=fits,note=note))
def fit(sys,plat,q,extra=''):
    return dict(sys=sys,plat=plat,src=ELOS,page=1,section=None,quote=q,rel='third-party',ready=False,note=(extra+single).strip())
# ScanBody22 / IO scan bodies in merged cells
E('inst-elos-blx-scanbody22','scan-body','Elos ScanBody22™ SB-SBX45-1 (Straumann BLX RB and WB)','SB-SBX45-1',
  [fit('sys-stmn-blx',pl,'- SB-SBX45-1 PMB-SBX45-1 HBE-SBX45-1',merged.format(rows='the RB and WB rows')) for pl in ['rb','wb']],'Column heading: "Scan Body22".')
E('inst-elos-tlx-scanbody22','scan-body','Elos ScanBody22™ SB-STX35-1 (Straumann TLX NT, RT, WT)','SB-STX35-1',
  [fit('sys-stmn-tlx',pl,'RT - SB-STX35-1 PMA-STX48-1',merged.format(rows='the NT, RT and WT rows')) for pl in ['nt','rt','wt']],'Column heading: "Scan Body22".')
E('inst-elos-certain-41-60-scanbody22','scan-body','Elos ScanBody22™ SB-BCE41-1 (Certain 4.1, 5.0, 6.0 mm)','SB-BCE41-1',
  [fit('sys-zv-certain',pl,'5.0 - SB-BCE41-1 PMA-BCE50-1',merged.format(rows='the 4.1, 5.0 and 6.0 rows')) for pl in ['certain-41','certain-50','certain-60']],'Column heading: "Scan Body22".')
E('inst-elos-exhex-34-io','scan-body','Elos Accurate® IO scan body IO 7A-A (ZimVie External Hex 3.4 mm)','IO 7A-A',
  [fit('sys-zv-exhex','exhex-34','3.4 IO 7A-A PMA-BEH34-1')],'Column heading: "IO Scan Body". Elos says IO scan bodies remain available for ZimVie External Hex.')
E('inst-elos-exhex-41-60-io','scan-body','Elos Accurate® IO scan body IO 7A-B (ZimVie External Hex 4.1, 5.0, 6.0 mm)','IO 7A-B',
  [fit('sys-zv-exhex',pl,'5.0 IO 7A-B PMA-BEH50-1',merged.format(rows='the 4.1, 5.0 and 6.0 rows')) for pl in ['exhex-41','exhex-50','exhex-60']],
  'Column heading: "IO Scan Body". Consistent with ZimVie: "The hex size of the 4.1 mm, 5.0 mm, and 6.0 mm is the same."')
# Hybrid Base Engaging (ti-base)
E('inst-elos-blx-hybridbase','ti-base','Elos Hybrid Base Engaging HBE-SBX45-1 (Straumann BLX RB and WB)','HBE-SBX45-1',
  [fit('sys-stmn-blx',pl,'- SB-SBX45-1 PMB-SBX45-1 HBE-SBX45-1',merged.format(rows='the RB and WB rows')) for pl in ['rb','wb']],'Column heading: "Hybrid Base Engaging". Other variants (H, G) not entered.')
for pl,lab,q in [('certain-34','3.4','PMB-BCE34-1 HBE-BCE34-1'),('certain-41','4.1','PMB-BCE41-1 HBE-BCE41-1'),('certain-50','5.0','PMB-BCE50-1 HBE-BCE50-1'),('certain-60','6.0','PMB-BCE60-1 HBE-BCE60-1')]:
    art=q.split()[1]
    E(f'inst-elos-{pl}-hybridbase','ti-base',f'Elos Hybrid Base Engaging {art} (Certain {lab} mm)',art,[fit('sys-zv-certain',pl,q)],'Column heading: "Hybrid Base Engaging". H variant not entered.')

json.dump(dict(instruments=inst),open('/home/user/implantmatch/data/entries/40-elos-thirdparty.json','w'),indent=1,ensure_ascii=False)
print([i['id'] for i in inst])
