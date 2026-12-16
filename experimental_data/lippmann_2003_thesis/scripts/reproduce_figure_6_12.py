#!/usr/bin/env python3
"""Verify repository samples against the exact source; recover ALL PDF vertices.
Usage: python reproduce_figure_6_12.py Dissertation.pdf OUTPUT_DIR
Requires PyMuPDF and Pillow. No source event-bin reconstruction."""
import csv, json, hashlib, sys, pathlib
import fitz
from PIL import Image, ImageDraw
base=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
sha=hashlib.sha256(src.read_bytes()).hexdigest(); doc=fitz.open(src);page=doc[124];ds=page.get_drawings()
def cv(v,a): return a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0])
def read(n): return list(csv.DictReader((base/'digitized'/n).open()))
clip=fitz.Rect(137,105,446,658);pix=page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip)
im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.save(out/'figure_6_12_source.png')
ov=im.copy();draw=ImageDraw.Draw(ov);full=[];ns=0
for panel in 'abcdefgh':
    f='6_12'+panel;m=json.loads((base/'scripts'/f'figure_{f}_calibration.json').read_text())
    assert sha==m['source_sha256']
    series={s['path']:s for s in m['series']};vertices={}
    for path,s in series.items():
        items=ds[path]['items']
        assert all(it[0]=='l' for it in items)
        assert all(abs(items[j][2]-items[j+1][1])<1e-4 for j in range(len(items)-1))
        points=[it[1] for it in items]+[items[-1][2]]
        assert len(points)==s['full_vertex_count'];vertices[path]=points
        for j,pt in enumerate(points):
            full.append([panel,m['snapshot_time_ns'],s['observable'],path,j,pt.x,pt.y,cv(pt.x,s['axis_x']),s['x_unit'],cv(pt.y,s['axis_y']),s['y_unit']])
    raw=read(f'figure_{f}_raw.csv');data=read(f'figure_{f}.csv')
    assert len(raw)==len(data)==m['point_count'];ns+=len(raw)
    for a,b in zip(raw,data):
        path,j=int(a['pdf_path_index']),int(a['vertex_index']);pt=vertices[path][j];s=series[path]
        x,y=float(a['x_pt']),float(a['y_pt'])
        assert max(abs(pt.x-x),abs(pt.y-y))<=.000501
        assert abs(cv(x,s['axis_x'])-float(b['x_value']))<1e-9*max(1,abs(cv(x,s['axis_x'])))
        assert abs(cv(y,s['axis_y'])-float(b['y_value']))<1e-9*max(1,abs(cv(y,s['axis_y'])))
        u,v=(pt.x-clip.x0)*3,(pt.y-clip.y0)*3;draw.ellipse((u-2,v-2,u+2,v+2),outline='#a000a0',width=1)
assert ns==1022 and len(full)==5398
with (out/'figure_6_12_full.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['panel','snapshot_time_ns','observable','pdf_path_index','vertex_index','x_pt','y_pt','x_value','x_unit','y_value','y_unit']);w.writerows(full)
ov.save(out/'figure_6_12_overlay.png')
print(ns,'sampled vertices verified;',len(full),'complete vertices recovered')
