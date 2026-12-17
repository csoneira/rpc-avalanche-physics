#!/usr/bin/env python3
"""Verify Phase 05 source coordinates, regenerate exact histogram raw coordinates and overlays.
Usage: python experimental_data/scripts/reproduce_phase05.py PDF_ROOT OUTPUT_ROOT
Dependencies: PyMuPDF, Pillow. Source PDFs are local, named by original upload or paper ID.
"""
import csv,json,hashlib,io,pathlib,sys
import fitz
from PIL import Image,ImageDraw
repo=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
def conv(v,c): return c[2]+(v-c[0])*(c[3]-c[2])/(c[1]-c[0])
def load(m):
    p=src/m['paper_id']/'original_paper.pdf'
    if not p.exists(): p=src/m['source_filename']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==m['source_sha256'],p
    return fitz.open(p)
def table(p): return list(csv.DictReader(p.open()))
for m in json.loads((repo/'phase05_manifest.json').read_text()):
    i,f=m['paper_id'],m['figure']; base=repo/i;target=out/i
    d=load(m);p=d[m['pdf_page_1based']-1]
    for sub in ['figures','validation','digitized']:(target/sub).mkdir(parents=True,exist_ok=True)
    if f in ['2_polya_mean','table_3']:
        clip=(80,90,500,700) if f=='2_polya_mean' else (32,46,560,125)
        p.get_pixmap(matrix=fitz.Matrix(3,3),clip=fitz.Rect(clip)).save(target/'figures'/f'{f}_source.png')
        continue
    if m.get('xref') is not None:
        im=Image.open(io.BytesIO(d.extract_image(m['xref'])['image'])).convert('RGB'); X=lambda x:x; Y=lambda y:y;rad=7
    else:
        clip=fitz.Rect(m['crop_pdf_points']);pix=p.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip)
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples);X=lambda x:(x-clip.x0)*3;Y=lambda y:(y-clip.y0)*3;rad=6;ds=p.get_drawings()
    im.save(target/'figures'/f'figure_{f}_source.png');ov=im.copy();dr=ImageDraw.Draw(ov)
    if f=='2c':
        runs=table(base/'digitized/figure_2c_runs.csv'); bins=table(base/'digitized/figure_2c_bins.csv'); assert len(runs)==m['run_count'] and len(bins)==400
        rr=[];expected=[]
        for a in runs:
            k,j,v=int(a['pdf_path_index']),int(a['item_index']),int(a['voltage_per_gap_V'])
            _,l,h=ds[k]['items'][j]; w=round((h.x-l.x)/1.3235);c=(202.323-l.y)*700/(202.323-64.502)
            assert abs(c-round(c))<.005 and int(a['displayed_count_per_bin'])==round(c)
            left,right=int(a['charge_left_AU']),int(a['charge_right_AU']);assert right-left==w and abs((h.x-l.x)/1.3235-w)<.02
            assert abs(l.x-(404.639+left*1.3235))<.03 and abs(h.x-(404.639+right*1.3235))<.03
            rr.append([k,j,v,l.x,h.x,l.y,w,round(c)]);expected.extend([[v,q,q+1,round(c),k,j] for q in range(left,right)])
            dr.line((X(l.x),Y(l.y),X(h.x),Y(h.y)),fill='red',width=1)
        assert [list(map(int,b.values())) for b in bins]==expected
        with (target/'digitized/figure_2c_raw.csv').open('w',newline='') as h:
            w=csv.writer(h);w.writerow(['pdf_path_index','item_index','voltage_per_gap_V','x_left_pt','x_right_pt','y_pt','width_bins','integer_display_count']);w.writerows(rr)
    else:
        rr=table(base/'digitized'/f'figure_{f}_raw.csv'); vv=table(base/'digitized'/f'figure_{f}.csv');assert len(rr)==len(vv)==m['point_count']
        cx=lambda x:10**conv(x,m['axis_x']) if m['log_x'] else conv(x,m['axis_x'])
        cy=lambda y:10**conv(y,m['axis_y']) if m['log_y'] else conv(y,m['axis_y'])
        for a,b in zip(rr,vv):
            x,y=float(a['x_source']),float(a['y_source'])
            if m.get('xref') is None:
                rect=ds[int(a['pdf_path_index'])]['rect'];assert max(abs(x-(rect.x0+rect.x1)/2),abs(y-(rect.y0+rect.y1)/2))<.001
            for v,z in [(cx(x),float(b[m['x_quantity']])),(cy(y),float(b[m['y_quantity']]))]:assert abs(v-z)<1e-7*max(1,abs(v))
            x,y=X(x),Y(y);dr.ellipse((x-rad,y-rad,x+rad,y+rad),outline='red',width=2)
    ov.save(target/'validation'/f'figure_{f}_overlay.png');print(i,f,'verified')
