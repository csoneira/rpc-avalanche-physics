#!/usr/bin/env python3
"""Regenerate the publication-ordered figure index and PNG gallery.
Run from experimental_data or any directory. Update figure_index.json when adding datasets;
phase worklogs are intentionally independent of the public figure index.
"""
import json, re
from pathlib import Path
root=Path(__file__).resolve().parents[1]
i=json.loads((root/'figure_index.json').read_text())
m=json.loads((root/'png_overlay_manifest.json').read_text())['records']
records=i['graphical_records']; direct=i['transcription_records']; names=i['publication_names']
def natural(v): return tuple(int(x) if x.isdigit() else x.lower() for x in re.split(r'(\d+)',v))
def link(label,p): return f'[{label}]({p})' if p else 'Pending'
def check(p):
    if p and not (root/p).is_file(): raise FileNotFoundError(p)
for a in records+direct:
    for k in ('data','source','overlay','reconstruction','review'): check(a.get(k))
    for p in a.get('additional_data',[]): check(p)
for p in m:
    for k in ('source','overlay'): check(p[k].removeprefix('experimental_data/'))
papers=sorted(set(a['paper'] for a in records+direct))
covered=sum(bool(a['source'] and a['overlay']) for a in records)
index=['# Visual review index','',
       '[Side-by-side PNG gallery](PNG_GALLERY.md) · [Benchmark catalogue](catalogue.csv) · [PNG provenance](png_overlay_manifest.json).',
       '',f'**Current coverage:** {len(m)} source/overlay PNG pairs ({len(set(a["source"] for a in m))} distinct source crops) covering {covered} of {len(records)} graphical records. {len(records)-covered} graphical records await source/overlay publication.',
       '', 'Organized by publication and original figure number. PNG previews are reduced-resolution; their palette and extraction limitations are documented in the provenance manifest. Reconstructed plots are not original-source evidence. All datasets remain provisional. Graphical records may share a crop, and rows are not independent observations.',
       '', '## Publications','']
gallery=['# Original figure and digitization comparison gallery','','[Complete visual-review index](VISUAL_REVIEW.md) · [PNG provenance](png_overlay_manifest.json).',
         '', 'Original published crops are shown beside extraction overlays, grouped by publication and original figure number. Click images to enlarge. Reduced-resolution thresholded or color-class previews are not a substitute for full-resolution independent review.','']
for paper in papers:
    label=names.get(paper,paper)
    index.append(f'- [{label}](#{re.sub(r"[^a-z0-9 -]","",label.lower()).replace(" ","-")})')
for paper in papers:
    label=names.get(paper,paper)
    index.extend(['',f'## {label}','',f'[Publication directory]({paper}/README.md)',''])
    rr=sorted([a for a in records if a['paper']==paper],key=lambda a:natural(a['figure']))
    dd=sorted([a for a in direct if a['paper']==paper],key=lambda a:natural(a['figure']))
    if rr:
        index.extend(['| Figure / observable | Data | Original PNG | Overlay PNG | Reconstruction | Review |','|---|---|---|---|---|---|'])
        for a in rr:
            data=' · '.join([link(a.get('data_label','CSV'),a['data'])]+[link(a.get('additional_data_label','Additional CSV'),p) for p in a.get('additional_data',[])])
            index.append(f"| {a['figure']} | {data} | {link('Original',a['source'])} | {link('Overlay',a['overlay'])} | {link('SVG',a['reconstruction']) if a['reconstruction'] else '—'} | {link('Notes',a['review']) if a['review'] else '—'} |")
    if dd:
        index.extend(['','### Printed values and supplementary evidence','','| Figure / table | Description | Data | Source crop |','|---|---|---|---|'])
        for a in dd: index.append(f"| {a['figure']} | {a['description']} | {link('CSV',a['data'])} | {link('Original',a['source'])} |")
    pp=[a for a in m if a['source'].startswith('experimental_data/'+paper+'/')]
    if not pp and not any(a['source'] for a in dd): continue
    gallery.extend(['',f'## {label}',''])
    for a in sorted(pp,key=lambda a:natural(a['overlay'].split('/')[-1])):
        s=a['source'].removeprefix('experimental_data/');o=a['overlay'].removeprefix('experimental_data/')
        f=o.split('/')[-1].removeprefix('figure_').removesuffix('_overlay.png')
        if paper=='lippmann_2003_thesis': f=f.replace('6_','6.',1)
        n=(a.get('segments') or 0)+(a.get('circles') or 0)
        gallery.extend([f'### Figure {f}','','| Original published figure | Extraction overlay |','|---|---|',f'| [![Original]({s})]({s}) | [![Overlay]({o})]({o}) |','',f'{n} graphical annotations. Preview: {a["w"]} × {a["h"]} px. '+a.get('source_note',''),''])
    seen=set()
    for a in dd:
        s=a['source']
        if not s or s in seen or any(p['source']=='experimental_data/'+s for p in pp): continue
        seen.add(s);gallery.extend([f"### Figure {a['figure']}: printed values",'',f'[![Original source]({s})]({s})','','Source crop for direct transcription, not a histogram overlay.',''])
for name,lines in [('VISUAL_REVIEW.md',index),('PNG_GALLERY.md',gallery)]: (root/name).write_text('\n'.join(lines).rstrip()+'\n')
