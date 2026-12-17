#!/usr/bin/env python3
"""Verify selected Phase 06 vector vertices and raster coordinates, recreate source PNGs and overlays.
Usage: python experimental_data/scripts/reproduce_phase06.py PDF_ROOT OUTPUT_ROOT
Dependencies: PyMuPDF and Pillow.
"""
import csv, json, hashlib, io, pathlib, sys
import fitz
from PIL import Image, ImageDraw
repo=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
def conv(v,c): return c[2]+(v-c[0])*(c[3]-c[2])/(c[1]-c[0])
for m in json.loads((repo/'phase06_manifest.json').read_text()):
    i,f=m['paper_id'],m['figure']; base=repo/i;target=out/i
    p=src/i/'original_paper.pdf'
    if not p.exists(): p=src/m['source_filename']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==m['source_sha256']
    d=fitz.open(p);page=d[m['pdf_page_1based']-1]
    for sub in ['figures','validation']: (target/sub).mkdir(parents=True,exist_ok=True)
    if f=='23_snapshots':
        page.get_pixmap(matrix=fitz.Matrix(3,3),clip=fitz.Rect(100,82,460,526)).save(target/'figures/figure_23_source.png')
        continue
    rows=list(csv.DictReader((base/'digitized'/f'figure_{f}_raw.csv').open()))
    physical=list(csv.DictReader((base/'digitized'/f'figure_{f}.csv').open()))
    assert len(rows)==len(physical)==m['point_count']
    if 'xref' in m:
        clip=m['crop_native_px']
        source=Image.open(io.BytesIO(d.extract_image(m['xref'])['image'])).convert('RGB')
        im=source.crop(clip); X=lambda x:x-clip[0];Y=lambda y:y-clip[1]
    else:
        clip=fitz.Rect(m['crop_pdf_points']);pix=page.get_pixmap(matrix=fitz.Matrix(4,4),clip=clip)
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        X=lambda x:(x-clip.x0)*4;Y=lambda y:(y-clip.y0)*4
        ds=page.get_drawings()
    im.save(target/'figures'/f'figure_{f}_source.png');ov=im.copy();dr=ImageDraw.Draw(ov)
    for a,b in zip(rows,physical):
        if 'xref' in m:
            x,y=int(a['x_px']),int(a['y_px'])
            assert 0<=x<source.width and 0<=y<source.height
            assert source.convert('L').getpixel((x,y))<155
        else:
            x,y=float(a['x_pt']),float(a['y_pt']);items=ds[int(a['pdf_path_index'])]['items'];v=int(a['vertex_index']);q=items[0][1] if v==0 else items[v-1][2]
            assert max(abs(x-q.x),abs(y-q.y))<.001
        u,v=conv(x,m['axis_x']),conv(y,m['axis_y']);v=10**v if m['log_y'] else v
        assert abs(u-float(b[m['x_quantity']]))<1e-7*max(1,abs(u))
        assert abs(v-float(b[m['y_quantity']]))<1e-7*max(1,abs(v))
        a,b=X(x),Y(y);dr.ellipse((a-5,b-5,a+5,b+5),outline='#0073e6' if 'xref' not in m else 'red',width=2)
    ov.save(target/'validation'/f'figure_{f}_overlay.png')
    print(i,f,len(rows),'verified')
