#!/usr/bin/env python3
"""Verify the extracted marker and analytical sample coordinates and render full-resolution comparisons.
Usage: python reproduce_figure_1.py /path/to/original.pdf /path/to/output
Requires PyMuPDF, NumPy, Pillow."""
import csv, json, hashlib, sys, pathlib
import fitz
import numpy as np
from PIL import Image, ImageDraw
base=pathlib.Path(__file__).resolve().parents[1]
m=json.loads((base/'scripts/figure_1_calibration.json').read_text())
src,out=map(pathlib.Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
assert hashlib.sha256(src.read_bytes()).hexdigest()==m['source_sha256']
doc=fitz.open(src); p=doc[m['pdf_page_1based']-1]; ds=p.get_drawings()
def read(n): return list(csv.DictReader((base/'digitized'/n).open()))
raw=read('figure_1_raw.csv'); data=read('figure_1.csv'); assert len(raw)==len(data)==32
def convert(v,axis,scale): a,b,c,d=axis;return (c+(v-a)*(d-c)/(b-a))*scale
def close(a,b,tol=1e-4): assert abs(a-float(b))<=tol,(a,b)
def check(a,b):
    for k,z in [('x_pt','multiplication_electrons'),('y_pt','probability_density_per_electron')]:
        v=convert(float(a[k]),m['axis_'+k[0]],m[k[0]+'_display_scale'])
        assert abs(v-float(b[z]))<=max(abs(v)*1e-8,1e-14)
for a,b in zip(raw,data):
    r=ds[int(a['pdf_path_index'])]['rect']
    close((r.x0+r.x1)/2,a['x_pt']);close((r.y0+r.y1)/2,a['y_pt']);check(a,b)
mr=read('figure_1_models_raw.csv'); md=read('figure_1_models.csv');assert len(mr)==len(md)==128
for s,ids in m['models']['paths'].items():
    pts=[]
    for i in ids:
        for item in ds[i]['items']:
            if item[0]=='l': pts.extend([(item[1].x,item[1].y),(item[2].x,item[2].y)])
            elif item[0]=='c':
                a,b,c,e=(np.array(q) for q in item[1:]); t=np.linspace(0,1,1001)[:,None]
                pts.extend((1-t)**3*a+3*(1-t)**2*t*b+3*(1-t)*t*t*c+t**3*e)
            else: raise ValueError(item[0])
    pts=np.asarray(pts);assert min(np.diff(pts[:,0]))>-1e-6
    for a,b in zip(mr,md):
        if a['series_id']==s:
            close(np.interp(float(a['x_pt']),pts[:,0],pts[:,1]),a['y_pt']);check(a,b)
clip=fitz.Rect(m['crop_pdf_points']); pix=p.get_pixmap(matrix=fitz.Matrix(4,4),clip=clip)
im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.save(out/'figure_1_source.png')
for rr,name,rad in [(raw,'figure_1_overlay.png',10),(mr,'figure_1_models_overlay.png',4)]:
    ov=im.copy();dr=ImageDraw.Draw(ov)
    for a in rr:
        x=(float(a['x_pt'])-clip.x0)*4;y=(float(a['y_pt'])-clip.y0)*4
        dr.ellipse((x-rad,y-rad,x+rad,y+rad),outline=(255,128,0),width=2)
    ov.save(out/name)
print('32 measured markers and 128 curve samples verified')
