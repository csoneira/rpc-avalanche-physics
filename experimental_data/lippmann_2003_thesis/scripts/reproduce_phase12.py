#!/usr/bin/env python3
"""Verify Phase 12 PDF vector intervals and regenerate full-resolution source/overlay PNGs.
Usage: python reproduce_phase12.py Dissertation.pdf OUTPUT_DIR [0103057v1.pdf]
Dependencies: PyMuPDF, Pillow, numpy."""
import csv, json, hashlib, sys, pathlib
import fitz
import numpy as np
from PIL import Image, ImageDraw
base=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True)
sha=hashlib.sha256(src.read_bytes()).hexdigest();doc=fitz.open(src)
def cv(v,a): return a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0])
def read(n): return list(csv.DictReader((base/'digitized'/n).open()))
primary=fitz.open(sys.argv[3]) if len(sys.argv)>3 else None
if primary:
    assert hashlib.sha256(pathlib.Path(sys.argv[3]).read_bytes()).hexdigest()=='5bfdf1c874ad36f14ea69f9ff60d313e1b32fd3647c55b16c83ef70e840f3f13'
for group,fs in [('6_8',('6_8a','6_8b')),('6_9',('6_9a','6_9b')),('6_10',('6_10',))]:
    m=json.loads((base/'scripts'/f'figure_{fs[0]}_calibration.json').read_text())
    page=doc[m['pdf_page_1based']-1];ds=page.get_drawings()
    clip=fitz.Rect(m['crop_pdf_points']);pix=page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip)
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);im.save(out/f'figure_{group}_source.png')
    ov=im.copy();draw=ImageDraw.Draw(ov)
    for f in fs:
        m=json.loads((base/'scripts'/f'figure_{f}_calibration.json').read_text())
        assert sha==m['source_sha256']
        raw=read(f'figure_{f}_raw.csv');data=read(f'figure_{f}.csv')
        expected=[]
        for s in m['series']:
            for k,it in enumerate(ds[s['path']]['items'][s['start']:s['end']],s['start']):
                assert it[0]=='l'
                a,b=it[1:]
                if b.x>a.x and abs(a.y-b.y)<.005:
                    expected.append((s['series_id'],s['path'],k,round(a.x,3),round(b.x,3),round((a.y+b.y)/2,3)))
            if primary and s['primary_pdf_path_index'] is not None:
                def coords(d): return np.array([[t[1].x,t[1].y,t[2].x,t[2].y] for t in d['items']]).reshape(-1,2)
                a,b=coords(ds[s['path']]),coords(primary[8].get_drawings()[s['primary_pdf_path_index']])
                assert a.shape==b.shape
                for j in (0,1):
                    assert max(abs(a[:,j]-np.polyval(np.polyfit(b[:,j],a[:,j],1),b[:,j])))<.003
        assert len(raw)==len(data)==len(expected)==m['point_count']
        for a,b,e in zip(raw,data,expected):
            assert (a['series_id'],int(a['pdf_path_index']),int(a['segment_index']))==e[:3]
            x0,x1,y=map(float,(a['x_left_pt'],a['x_right_pt'],a['y_pt']))
            assert (x0,x1,y)==e[3:]
            q0,q1=cv(x0,m['axis_x']),cv(x1,m['axis_x']);v=10**cv(y,m['axis_y'])
            assert abs(q0-float(b['q_left_pC']))<1e-8
            assert abs(q1-float(b['q_right_pC']))<1e-8
            assert abs(v-float(b['displayed_level']))<1e-8*max(1,v)
            floor=abs(y-m['log_floor_pt'])<.02
            assert int(b['at_log_floor'])==floor
            assert bool(b['nonfloor_displayed_count'])== (not floor)
            u,w=((x0+x1)/2-clip.x0)*3,(y-clip.y0)*3
            draw.line((u,w-3,u,w+3),fill='#e31b23',width=2)
        print(f,len(raw),'verified')
    ov.save(out/f'figure_{group}_overlay.png')
