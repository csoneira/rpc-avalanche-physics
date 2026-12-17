#!/usr/bin/env python3
"""Check exact plotted polyline vertices and conversions, render full-resolution PNG comparison.
Usage: python reproduce_figure_6_22.py Dissertation.pdf OUTPUT_DIR
Requires PyMuPDF and Pillow."""
import csv, json, hashlib, sys, pathlib
import fitz
from PIL import Image, ImageDraw
base=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
doc=fitz.open(src);p=doc[134];ds=p.get_drawings()
def cv(x,c): return c[2]+(x-c[0])*(c[3]-c[2])/(c[1]-c[0])
def read(n): return list(csv.DictReader((base/'digitized'/n).open()))
clip=fitz.Rect(148,138,439,625);pix=p.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip)
im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.save(out/'figure_6_22_source.png');ov=im.copy();dr=ImageDraw.Draw(ov)
for f in ('a','b'):
    m=json.loads((base/'scripts'/f'figure_6_22{f}_calibration.json').read_text())
    assert hashlib.sha256(src.read_bytes()).hexdigest()==m['source_sha256']
    raw=read(f'figure_6_22{f}_raw.csv');data=read(f'figure_6_22{f}.csv')
    assert len(raw)==len(data)==m['point_count']
    for a,b in zip(raw,data):
        d=ds[int(a['pdf_path_index'])];j=int(a['vertex_index']);v=d['items'][0][1] if j==0 else d['items'][j-1][2]
        x,y=float(a['x_pt']),float(a['y_pt'])
        assert max(abs(x-v.x),abs(y-v.y))<1e-4
        t,q=cv(x,m['axis_x']),cv(y,m['axis_y']);q=10**q if m['log_y'] else q
        assert abs(t-float(b['time_arbitrary_units']))<1e-7*max(1,abs(t))
        assert abs(q-float(b[m['y_quantity']]))<1e-7*max(1,abs(q))
        u,v=(x-clip.x0)*3,(y-clip.y0)*3;dr.ellipse((u-6,v-6,u+6,v+6),outline='#ff8000',width=2)
    print(f,len(raw),'verified')
ov.save(out/'figure_6_22_overlay.png')
