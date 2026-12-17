#!/usr/bin/env python3
"""Extract all Figure 7 marker centres from the archived source PDF and render evidence.
Usage: python reproduce_figure_7.py [output_dir]
Requires PyMuPDF and Pillow. No network access or fitting.
"""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
import fitz
from PIL import Image, ImageDraw

base = Path(__file__).resolve().parents[1]
record = json.loads((base.parent / 'phase19_manifest.json').read_text())['records'][0]
source = base / 'original_paper.pdf'
assert hashlib.sha256(source.read_bytes()).hexdigest() == record['source_pdf_sha256']
doc = fitz.open(source)
raw = doc.xref_stream(record['form_object'])
assert hashlib.sha256(raw).hexdigest() == record['decoded_stream_sha256']
pattern = r'(?m)^([\d.]+) ([\d.]+) m\n' + r'([\d.]+) ([\d.]+) l\n' * 5 + r'f\*'
points = []
for m in re.finditer(pattern, raw.decode('latin1')):
    pts = [tuple(map(float, m.groups()[i:i+2])) for i in range(0,12,2)]
    xs, ys = zip(*pts)
    if abs(max(xs)-min(xs)-6.5)<1e-6 and abs(max(ys)-min(ys)-6.5)<1e-6:
        points.append(((min(xs)+max(xs))/2, (min(ys)+max(ys))/2, m.start()))
points.sort()
assert len(points)==16
def cv(v, a):
    return a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0])
out = Path(sys.argv[1]) if len(sys.argv)>1 else base/'reproduction_figure_7'
out.mkdir(parents=True,exist_ok=True)
with (base/'digitized/figure_7.csv').open() as f:
    published = list(csv.DictReader(f))
assert len(published)==len(points)
for (x,y,o), row in zip(points,published):
    assert abs(float(row['form_x_pt'])-x)<1e-7
    assert abs(float(row['form_y_pt'])-y)<1e-7
    assert int(row['form_stream_byte_offset'])==o
    assert abs(float(row['applied_field_kV_mm'])-cv(x,record['x_axis_calibration']))<1e-7
    assert abs(float(row['applied_field_kV_cm'])-10*cv(x,record['x_axis_calibration']))<1e-7
    assert abs(float(row['alpha_Qind_over_Qtot_mm_inv'])-cv(y,record['y_axis_calibration']))<1e-7
# Regenerate numerical files from the exact PDF marker paths.
with (out/'figure_7.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(published[0].keys())
    for i,(x,y,o) in enumerate(points):
        ex=cv(x,record['x_axis_calibration']);ay=cv(y,record['y_axis_calibration'])
        w.writerow([record['dataset_id'],i,f'{x:.5f}',f'{y:.5f}',o,f'{ex:.8f}',f'{10*ex:.8f}',f'{ay:.8f}',f"{record['x_digitization_bound_kV_mm']:.8f}",f"{record['y_digitization_bound_mm_inv']:.8f}"])
with (out/'figure_7_raw.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n');w.writerow(['point_index','form_object','form_x_pt','form_y_pt','form_stream_byte_offset','marker_width_form_pt','marker_height_form_pt'])
    for i,(x,y,o) in enumerate(points):
        w.writerow([i,105,f'{x:.5f}',f'{y:.5f}',o,6.5,6.5])
for name in ['figure_7.csv','figure_7_raw.csv']:
    assert (out/name).read_bytes()==(base/'digitized'/name).read_bytes()
# Render exactly the source form vector operators with a documented font substitution.
d=fitz.open();p=d.new_page(width=524,height=508);p.insert_font(fontname='helv')
p.draw_rect(fitz.Rect(0,0,1,1));content=p.get_contents()[-1]
d.update_stream(content,b'q 1 0 0 1 -29 -163 cm\n'+raw.replace(b'/TT0 ',b'/helv ')+b'\nQ')
pix=d[0].get_pixmap(matrix=fitz.Matrix(1,1),alpha=False)
im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
ov=im.copy();draw=ImageDraw.Draw(ov)
for x,y,_ in points:
    u,v=x-29,671-y
    draw.ellipse((u-6,v-6,u+6,v+6),outline='#a000a0',width=2)
for name,img in [('source',im),('overlay',ov)]:
    img.save(out/f'figure_7_{name}_full.png')
    pal=Image.new('P',(1,1));pal.putpalette([255,255,255,0,0,0,160,0,160,135,135,135]+[255,255,255]*252)
    img.resize((260,252),Image.Resampling.LANCZOS).quantize(palette=pal,dither=Image.Dither.NONE).save(out/f'figure_7_{name}_preview.png',bits=2,optimize=True)
# For an embedded-font authoritative rendering, use the complete source page.
doc[4].get_pixmap(matrix=fitz.Matrix(3,3),alpha=False).save(out/'original_page_5.png')
print('Verified all 16 exact vector centres, regenerated CSVs and previews.')
