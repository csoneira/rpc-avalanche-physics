#!/usr/bin/env python3
"""Regenerate physical CSVs and overlay images from recorded source coordinates.
Usage: python experimental_data/scripts/reproduce_phase04.py PDF_ROOT OUTPUT_ROOT
Requires PyMuPDF and Pillow. Raster markers are manually selected, not automatically inferred.
"""
import csv, json, hashlib, io, pathlib, sys
import fitz
from PIL import Image, ImageDraw
repo=pathlib.Path(__file__).resolve().parents[1]
src,out=map(pathlib.Path,sys.argv[1:3])
def conv(v,c): return c[2]+(v-c[0])*(c[3]-c[2])/(c[1]-c[0])
def fmt(v): return '' if v is None else format(v,'.8g') if isinstance(v,float) else v
for m in json.loads((repo/'phase04_manifest.json').read_text()):
    id,f=m['paper_id'],m['figure']; base=repo/id
    p=src/id/'original_paper.pdf'
    if not p.exists(): p=src/m['source_filename']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==m['source_sha256'],p
    doc=fitz.open(p); page=doc[m['pdf_page_1based']-1]; clip=m['crop_pdf_points']
    if m['xref'] is not None:
        im=Image.open(io.BytesIO(doc.extract_image(m['xref'])['image'])).convert('RGB')
        rect=clip or [0,0,*im.size]; im=im.crop(rect); X=lambda x:x-rect[0];Y=lambda y:y-rect[1]; rad=8
    else:
        rect=fitz.Rect(clip); pix=page.get_pixmap(matrix=fitz.Matrix(3,3),clip=rect)
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        X=lambda x:(x-rect.x0)*3;Y=lambda y:(y-rect.y0)*3;rad=6;draws=page.get_drawings()
    target=out/id
    for sub in ['figures','validation','digitized']:(target/sub).mkdir(parents=True,exist_ok=True)
    im.save(target/'figures'/f'figure_{f}_source.png');overlay=im.copy();draw=ImageDraw.Draw(overlay)
    rows=list(csv.DictReader((base/'digitized'/f'figure_{f}_raw.csv').open()))
    assert len(rows)==m['point_count']
    cy=lambda y:10**conv(y,m['axis_y']) if m['log_y'] else conv(y,m['axis_y'])
    result=[]
    for a in rows:
        x,y=float(a['x_source']),float(a['y_source']); t=float(a['error_top_source']) if a['error_top_source'] else None;b=float(a['error_bottom_source']) if a['error_bottom_source'] else None
        if m['xref'] is None:
            brect=draws[int(a['errorbar_path'])]['rect']; mr=draws[int(a['marker_path'])]['rect']
            assert abs((mr.x0+mr.x1)/2-x)<.01 and abs((mr.y0+mr.y1)/2-y)<.5
            assert max(abs((brect.x0+brect.x1)/2-x),abs((brect.y0+brect.y1)/2-y),abs(brect.y0-t),abs(brect.y1-b))<.001
        u,v=conv(x,m['axis_x']),cy(y); sign=-1 if id=='stocco_et_al_2024' and f=='2' and u<145 else 1
        lo=None if t is None else v-min(cy(t),cy(b));hi=None if t is None else max(cy(t),cy(b))-v
        bd=m['coordinate_bound'];dx=abs(conv(x+bd,m['axis_x'])-u);dy=max(abs(cy(y+bd)-v),abs(cy(y-bd)-v))
        result.append([a['series_id'],a['point_index'],u,v,sign,lo,hi,dx,dy])
        z,w=X(x),Y(y);draw.ellipse((z-rad,w-rad,z+rad,w+rad),outline='red',width=2)
    overlay.save(target/'validation'/f'figure_{f}_overlay.png')
    with (target/'digitized'/f'figure_{f}.csv').open('w',newline='') as h:
        w=csv.writer(h,lineterminator='\n');w.writerow(['series_id','point_index',m['x_quantity'],m['y_quantity'],'sign_of_observable','y_err_minus_as_plotted','y_err_plus_as_plotted','x_digitization_bound','y_digitization_bound']);w.writerows([[fmt(v) for v in q] for q in result])
    print(id,f,len(rows),'reproduced')
