#!/usr/bin/env python3
"""Regenerate packed vector-marker multiplicities and grayscale source crops from exact PDF."""
import base64,collections,hashlib,io,json,struct,sys
from pathlib import Path
import fitz
from PIL import Image
pdf,d=map(Path,sys.argv[1:])
cfg=json.loads((d/'figure_6_phase44_calibration.json').read_text())
assert hashlib.sha256(pdf.read_bytes()).hexdigest()==cfg['pdf_sha256']
expected=json.loads((d/'raw/figure_6_phase44_packed_geometry.json').read_text())['packed']
with fitz.open(pdf) as doc:
 p=doc[cfg['page_index']];ds=p.get_drawings()
 assert len(ds)==5757
 for k,c in cfg['panels'].items():
  counts=collections.Counter()
  for q in ds[slice(*c['path_range'])]:
   assert q['type']=='f' and len(q['items'])==4
   r=q['rect'];x=(r.x0+r.x1)/2;y=(r.y0+r.y1)/2
   gx=round(x/.12);gy=round((y-.08)/.12)
   assert abs(x-gx*.12)<.0001 and abs(y-gy*.12-.08)<.0001
   counts[gx,gy]+=1
  assert len(counts)==c['unique'] and sum(counts.values())==c['paths']
  a,b=c['min_grid'];raw=b''.join(struct.pack('>I',((x-a)<<20)|((y-b)<<10)|n) for (x,y),n in sorted(counts.items()))
  assert base64.b64encode(raw).decode()==expected[k]
  pix=p.get_pixmap(matrix=fitz.Matrix(1,1),clip=fitz.Rect(*c['crop']),colorspace=fitz.csGRAY,alpha=False)
  im=Image.frombytes('L',(pix.width,pix.height),pix.samples);buf=io.BytesIO();im.save(buf,format='PNG',optimize=True)
  assert hashlib.sha256(buf.getvalue()).hexdigest()==c['sha256']
  (d/'figures'/f'figure_6_{k}_source.png').write_bytes(buf.getvalue())
print('Exact packed geometry and source hashes verified.')
