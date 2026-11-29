# Elos Accurate (third-party part maker) rows for Stage 2 group-1 systems, from the Elos Product Overview ver 29 p.1.
# Third-party only: each fit is labeled third-party and not ready for "verified" until a second independent source is added.
import json
ELOS='src-elos-overview'
single='Third-party only: the Elos (RoW) product overview is the only source here; a second independent source is still needed. US availability not stated.'
rows=[ # sys, plat, label, quote (row text), {kind: article}
 ('sys-stmn-bl','nc','Straumann Bone Level NC','Bone Level SBO NC - SB-SBO33-1 PMA-SBO33-1 PMB-SBO33-1 HBE-SBO33-1',{'scan-body':'SB-SBO33-1','analog':'PMA-SBO33-1','ti-base':'HBE-SBO33-1'}),
 ('sys-stmn-bl','rc','Straumann Bone Level RC','RC - SB-SBO41-1 PMA-SBO41-1 PMB-SBO41-1 HBE-SBO41/48-1',{'scan-body':'SB-SBO41-1','analog':'PMA-SBO41-1','ti-base':'HBE-SBO41/48-1'}),
 ('sys-stmn-tl','rn','Straumann Tissue Level RN','Standard RN - SB-SSY48-1 PMA-SSY48-1 PMB-SSY48-1 HBE-SSY48-1',{'scan-body':'SB-SSY48-1','analog':'PMA-SSY48-1','ti-base':'HBE-SSY48-1'}),
 ('sys-stmn-tl','wn','Straumann Tissue Level WN','WN - SB-SSY65-1 PMA-SSY65-1 PMB-SSY65-1 HBE-SSY65-1',{'scan-body':'SB-SSY65-1','analog':'PMA-SSY65-1','ti-base':'HBE-SSY65-1'}),
 ('sys-bh-internal','bh-30','BioHorizons Internal 3.0','3.0 - SB-BHI30-1 PMA-BHI30-1',{'scan-body':'SB-BHI30-1','analog':'PMA-BHI30-1'}),
 ('sys-bh-internal','bh-35','BioHorizons Internal 3.5','BioHorizons lnternal BHI 3.5 - SB-BHI35-1 PMA-BHI35-1',{'scan-body':'SB-BHI35-1','analog':'PMA-BHI35-1'}),
 ('sys-bh-internal','bh-45','BioHorizons Internal 4.5','4.5 - SB-BHI45-1 PMA-BHI45-1',{'scan-body':'SB-BHI45-1','analog':'PMA-BHI45-1'}),
 ('sys-bh-internal','bh-57','BioHorizons Internal 5.7','5.7 - SB-BHI57-1 PMA-BHI57-1',{'scan-body':'SB-BHI57-1','analog':'PMA-BHI57-1'}),
 ('sys-mg-anyridge','mg-anyridge','MegaGen AnyRidge','AnyRidge® MAR 3.5 - SB-MAR35-1 PMA-MAR35-1',{'scan-body':'SB-MAR35-1','analog':'PMA-MAR35-1'}),
]
NAME={'scan-body':'Elos Accurate® ScanBody22™','analog':'Elos Accurate® Print Model Analog','ti-base':'Elos Accurate® Hybrid Base, engaging'}
EXTRA={'sys-mg-anyridge':' Elos labels the AnyRidge row "3.5"; MegaGen says AnyRidge has one connection for all fixtures.','sys-bh-internal':' The Elos overview spells it "BioHorizons lnternal".'}
inst=[]
for sys,plat,lab,q,parts in rows:
    for kind,art in parts.items():
        inst.append(dict(id=f'inst-elos-{plat}-{kind}',kind=kind,name=f'{NAME[kind]} {art} ({lab})',manufacturer='Elos Medtech',articleNumbers=[art],fitsConnectionIds=[],
          fits=[dict(sys=sys,plat=plat,src=ELOS,page=1,section=None,quote=q,rel='third-party',ready=False,note=single+EXTRA.get(sys,''))],
          note='Columns in the Elos overview: SB = Scan Body22, PMA = Print Model Analog, HBE = Hybrid Base engaging.'))
json.dump(dict(instruments=inst),open('data/entries/41-elos-group1.json','w'),indent=1,ensure_ascii=False)
print(len(inst))
