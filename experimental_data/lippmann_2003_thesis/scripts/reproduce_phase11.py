#!/usr/bin/env python3
"""Verify all Phase 11 graphical samples from the original PDF; render full-resolution evidence.
Usage: python reproduce_phase11.py Dissertation.pdf OUTPUT_DIR
Requires PyMuPDF and Pillow."""
import csv, json, hashlib, sys, pathlib, math
import fitz
from PIL import Image, ImageDraw
base=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
doc=fitz.open(src);sha=hashlib.sha256(src.read_bytes()).hexdigest()
def cv(v,c): return c[2]+(v-c[0])*(c[3]-c[2])/(c[1]-c[0])
def inv(v,c): return c[0]+(v-c[2])*(c[1]-c[0])/(c[3]-c[2])
def read(n): return list(csv.DictReader((base/'digitized'/n).open()))
for group,fs in [('6_3',('6_3a','6_3b')),('6_4',('6_4_simulation','6_4_measurement'))]:
    m=json.loads((base/'scripts'/f'figure_{fs[0]}_calibration.json').read_text())
    page=doc[m['pdf_page_1based']-1];ds=page.get_drawings()
    clip=fitz.Rect(m['crop_pdf_points']);pix=page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.save(out/f'figure_{group}_source.png')
    ov=im.copy();draw=ImageDraw.Draw(ov)
    for f in fs:
        m=json.loads((base/'scripts'/f'figure_{f}_calibration.json').read_text())
        assert sha==m['source_sha256']
        raw=read(f'figure_{f}_raw.csv');data=read(f'figure_{f}.csv')
        assert len(raw)==len(data)==m['point_count']
        for a,b in zip(raw,data):
            path=int(a['pdf_path_index'])
            if group=='6_3':
                y=inv(math.log10(float(a['charge_pC'])),m['axis_y'])
                hits=[]
                for k,it in enumerate(ds[path]['items']):
                    u,v=it[1:]
                    if u.y>=y>=v.y and u.y!=v.y:
                        hits.append((k,u.x+(v.x-u.x)*(y-u.y)/(v.y-u.y)))
                k,x=hits[0];assert k==int(a['segment_index'])
                assert abs(cv(x,m['axis_x'])-float(b['time_ns']))<1e-7
            else:
                r=ds[path]['rect'];x=(r.x0+r.x1)/2;y=(r.y0+r.y1)/2
                assert abs(cv(x,m['axis_x'])-float(b['applied_field_kV_cm']))<1e-5
                assert abs(cv(y,m['axis_y'])-float(b['effective_growth_rate_GHz']))<1e-5
            assert max(abs(x-float(a['x_pt'])),abs(y-float(a['y_pt'])))<1e-4
            x,y=(x-clip.x0)*3,(y-clip.y0)*3
            draw.ellipse((x-5,y-5,x+5,y+5),outline='#ff8000',width=2)
        print(f,len(raw),'verified')
    ov.save(out/f'figure_{group}_overlay.png')
