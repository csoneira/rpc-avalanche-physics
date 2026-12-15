#!/usr/bin/env python3
"""Verify the exact PDF marker coordinates and physical conversions; render full-resolution PNG evidence.
Usage: python reproduce_phase09.py Dissertation.pdf OUTPUT_DIR
Dependencies: PyMuPDF, Pillow."""
import csv, json, hashlib, pathlib, sys
import fitz
from PIL import Image, ImageDraw
base=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
doc=fitz.open(src)
def rows(n): return list(csv.DictReader((base/'digitized'/n).open()))
def cv(x,c): return c[2]+(x-c[0])*(c[3]-c[2])/(c[1]-c[0])
for f in ('6_15','6_16'):
    m=json.loads((base/'scripts'/f'figure_{f}_calibration.json').read_text())
    assert hashlib.sha256(src.read_bytes()).hexdigest()==m['source_sha256']
    p=doc[m['pdf_page_1based']-1];ds=p.get_drawings()
    raw=rows(f'figure_{f}_raw.csv');data=rows(f'figure_{f}.csv')
    assert len(raw)==len(data)==45
    clip=fitz.Rect(m['crop_pdf_points']);pix=p.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    im.save(out/f'figure_{f}_source.png');ov=im.copy();dr=ImageDraw.Draw(ov)
    for a,b in zip(raw,data):
        g=float(a['gap_mm']);i=int(a['pdf_path_index']);j=int(a['item_start'])
        if f=='6_15':
            rect=ds[i]['rect'];x=(rect.x0+rect.x1)/2;y=(rect.y0+rect.y1)/2
        else:
            k={.1:4,.2:5,.3:3}[g]
            pts=[v for t in ds[i]['items'][j:j+k] for v in t[1:] if isinstance(v,fitz.Point)]
            x=(min(v.x for v in pts)+max(v.x for v in pts))/2
            y=(min(v.y for v in pts)+max(v.y for v in pts))/2
        assert abs(x-float(a['x_pt']))<1e-4 and abs(y-float(a['y_pt']))<1e-4
        u=cv(float(a['x_pt']),m['axis_x'])*10;v=10**cv(float(a['y_pt']),m['axis_y'])
        assert abs(u-float(b['applied_field_kV_cm']))<1e-7*max(1,u)
        assert abs(v-float(b[m['y_quantity']]))<1e-7*max(1,v)
        x,y=(x-clip.x0)*3,(y-clip.y0)*3
        dr.ellipse((x-8,y-8,x+8,y+8),outline='red',width=2)
    ov.save(out/f'figure_{f}_overlay.png')
    print(f, '45 markers verified')
