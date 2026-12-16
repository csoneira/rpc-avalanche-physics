#!/usr/bin/env python3
"""Verify the extracted horizontal intervals and regenerate full-resolution overlays.
Usage: python reproduce_figure_6_13_6_14.py Dissertation.pdf OUTPUT_DIR
Requires PyMuPDF and Pillow."""
import csv, json, hashlib, sys, pathlib
import fitz
from PIL import Image, ImageDraw
base=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
sha=hashlib.sha256(src.read_bytes()).hexdigest(); doc=fitz.open(src); page=doc[125];ds=page.get_drawings()
def cv(v,a): return a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0])
def read(n): return list(csv.DictReader((base/'digitized'/n).open()))
for f in ('6_13','6_14'):
    m=json.loads((base/'scripts'/f'figure_{f}_calibration.json').read_text())
    assert sha==m['source_sha256']
    raw=read(f'figure_{f}_raw.csv');data=read(f'figure_{f}.csv');expected=[]
    for s in m['series']:
        for j,it in enumerate(ds[s['path']]['items'][s['start']:s['end']],s['start']):
            typ,a,b=it;assert typ=='l'
            if b.x>a.x and abs(a.y-b.y)<.005:expected.append((s['series_id'],s['path'],j,round(a.x,3),round(b.x,3),round((a.y+b.y)/2,3)))
    assert len(raw)==len(data)==len(expected)==m['point_count']
    clip=fitz.Rect(m['crop_pdf_points']);pix=page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.save(out/f'figure_{f}_source.png')
    ov=im.copy();draw=ImageDraw.Draw(ov)
    for a,b,e in zip(raw,data,expected):
        assert (a['series_id'],int(a['pdf_path_index']),int(a['segment_index']))==e[:3]
        l,h,y=map(float,(a['x_left_pt'],a['x_right_pt'],a['y_pt']));assert (l,h,y)==e[3:]
        z=cv(y,m['axis_y']);v=10**z if m['log_y'] else z
        assert abs(cv(l,m['axis_x'])-float(b['q_left_pC']))<1e-8
        assert abs(cv(h,m['axis_x'])-float(b['q_right_pC']))<1e-8
        assert abs(v-float(b['displayed_level']))<1e-8*max(1,v)
        x,w=((l+h)/2-clip.x0)*3,(y-clip.y0)*3
        draw.line((x,w-3,x,w+3),fill='red',width=2)
    ov.save(out/f'figure_{f}_overlay.png')
    print(f,len(raw),'verified')
