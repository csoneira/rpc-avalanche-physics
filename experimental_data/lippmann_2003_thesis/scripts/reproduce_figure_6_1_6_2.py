#!/usr/bin/env python3
"""Verify the vector coordinates from the source PDF and regenerate full-resolution overlays.
Usage: python reproduce_figure_6_1_6_2.py Dissertation.pdf OUTPUT_DIR
Requires PyMuPDF and Pillow."""
import csv, json, hashlib, sys, pathlib
import fitz
from PIL import Image, ImageDraw
base=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
sha=hashlib.sha256(src.read_bytes()).hexdigest(); doc=fitz.open(src); page=doc[113];ds=page.get_drawings()
def cv(v,a): return a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0])
def read(n): return list(csv.DictReader((base/'digitized'/n).open()))
def close(a,b,tol=1e-7): assert abs(a-float(b))<=tol,(a,b)
for g in ('6_1','6_2'):
    m=json.loads((base/'scripts'/f'figure_{g}a_calibration.json').read_text())
    clip=fitz.Rect(m['crop_pdf_points']);pix=page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.save(out/f'figure_{g}_source.png')
    ov=im.copy();draw=ImageDraw.Draw(ov)
    for f in (g+'a',g+'b'):
        m=json.loads((base/'scripts'/f'figure_{f}_calibration.json').read_text());assert sha==m['source_sha256']
        raw=read(f'figure_{f}_raw.csv');data=read(f'figure_{f}.csv');assert len(raw)==len(data)==m['point_count']
        expected=[]
        for s in m['series']:
            items=ds[s['path_index']]['items']
            for j,it in enumerate(items):
                typ,u,v=it;assert typ=='l'
                if f.endswith('a'): expected.append((s,j,round(u.x,3),round(u.y,3)))
                elif v.x>u.x and abs(v.y-u.y)<.005: expected.append((s,j,round(u.x,3),round(v.x,3),round((u.y+v.y)/2,3)))
            if f.endswith('a'):expected.append((s,len(items),round(v.x,3),round(v.y,3)))
        assert len(expected)==len(raw)
        for a,b,e in zip(raw,data,expected):
            s,j,*values=e;assert a['space_charge']==b['space_charge']==s['space_charge'];assert int(a['pdf_path_index'])==int(b['pdf_path_index'])==s['path_index']
            if f.endswith('a'):
                assert int(a['vertex_index'])==int(b['vertex_index'])==j
                x,y=values;assert (float(a['x_pt']),float(a['y_pt']))==(x,y)
                close(cv(x,s['axis_x']),b['time_ns']);close(cv(y,s['axis_y']),b['average_induced_charge_pC'])
                u,w=(x-clip.x0)*3,(y-clip.y0)*3;draw.ellipse((u-2,w-2,u+2,w+2),outline='#0077dd',width=1)
            else:
                assert int(a['segment_index'])==int(b['segment_index'])==j
                x0,x1,y=values;assert tuple(map(float,(a['x_left_pt'],a['x_right_pt'],a['y_pt'])))==(x0,x1,y)
                close(cv(x0,s['axis_x']),b['time_left_ns']);close(cv(x1,s['axis_x']),b['time_right_ns']);close(cv(y,s['axis_y']),b['displayed_count_level'])
                u,w=((x0+x1)/2-clip.x0)*3,(y-clip.y0)*3;draw.line((u,w-2,u,w+2),fill='#0077dd',width=1)
        print(f,len(raw),'verified')
    ov.save(out/f'figure_{g}_overlay.png')
