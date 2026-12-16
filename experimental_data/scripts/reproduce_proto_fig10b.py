#!/usr/bin/env python3
"""Conservative manual extraction, Proto et al. Figure 10(b). Requires PyMuPDF and Pillow."""
import argparse, base64, csv, hashlib, io, json
from pathlib import Path
import fitz
from PIL import Image

PDF_HASH = 'ef0549aa0e1dfb230d652fd5667e60115eedd049a17e44d9b124e04e5579161a'
SOURCE_HASH = 'bf3e397855894fc0019ef456b4d49e343f75dfcb6ab753076f7a77470e90d1b2'
PICKS = [(326,346,429.5),(346,366,485.5),(366,386,508.5),(386,406,525.5),(406,426,536.5),(426,445.5,548.5)]
XT = [(127.5,0),(221.5,5),(315,10),(409,15),(503,20),(596.5,25),(690.5,30),(784,35),(877.5,40)]
YT = [(579.5,0),(506,50),(432.5,100),(359,150),(285,200),(211.5,250),(138,300),(64.5,350)]
CROP = (320,416,456,560)
X=lambda x: (x-127.5)*40/750
Y=lambda y: (579.5-y)*350/515
PX=lambda x:127.5+x*750/40
PY=lambda y:579.5-y*515/350

def comparison(rows, source, box):
    x0,y0,x1,y1=box; w=x1-x0; h=y1-y0
    scale=2 if w<200 else 1
    width=3*w*scale+40; height=h*scale+75
    image=base64.b64encode(source).decode('ascii')
    mime='jpeg'
    marks=[]
    for row in rows:
        l,r,y=PX(float(row['ratio_left']))-x0,PX(float(row['ratio_right']))-x0,PY(float(row['displayed_entries']))-y0
        marks.append(f'<path d="M {l:.6f} {y:.6f} H {r:.6f}" stroke="#0079c1" stroke-width="1.5" fill="none"/>')
    lines=''.join(marks)
    s=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}" height="{height}" viewBox="0 0 {width} {height}" font-family="Arial,sans-serif"><rect width="100%" height="100%" fill="white"/><defs><image id="source" width="{w}" height="{h}" xlink:href="data:image/{mime};base64,{image}"/></defs>'
    for i,title in enumerate(('Source','CSV reconstruction','Source + CSV')):
        tx=10+i*(w*scale+10)
        s+=f'<text x="{tx}" y="22" font-size="14">{title}</text><g transform="translate({tx},32) scale({scale})"><rect width="{w}" height="{h}" fill="white" stroke="#aaa"/>'
        if i!=1:s+='<use xlink:href="#source"/>'
        if i!=0:s+=lines
        s+='</g>'
    s+=f'<text x="10" y="{height-18}" font-size="12">Proto Fig. 10(b), 1% Cl-HFO; six resolved red spans only. Coordinates relative to native source.</text></svg>\n'
    return s

def main():
    p=argparse.ArgumentParser();p.add_argument('pdf',type=Path);p.add_argument('out',type=Path);args=p.parse_args();out=args.out;out.mkdir(parents=True,exist_ok=True)
    assert hashlib.sha256(args.pdf.read_bytes()).hexdigest()==PDF_HASH
    with fitz.open(args.pdf) as doc: source=doc.extract_image(243)['image']
    assert hashlib.sha256(source).hexdigest()==SOURCE_HASH
    im=Image.open(io.BytesIO(source)).convert('RGB');assert im.size==(1017,684)
    (out/'figure_10b_source.jpg').write_bytes(source)
    crop=im.crop(CROP); buf=io.BytesIO();crop.save(buf,format='JPEG',quality=85,subsampling=0,optimize=True); display=buf.getvalue();(out/'figure_10b_crop_display.jpg').write_bytes(display)
    raw=out/'figure_10b_partial_pixels.csv';data=out/'figure_10b_partial.csv'
    with raw.open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['series','span_index','left_px','right_px','top_px','edge_status'])
        for i,(l,r,y) in enumerate(PICKS):w.writerow(['avalanche',i,l,r,y,'visible_step_edges'])
    with raw.open() as f,data.open('w',newline='') as g:
        w=csv.writer(g,lineterminator='\n');w.writerow(['series','span_index','left_px','right_px','top_px','ratio_left','ratio_right','displayed_entries','edge_status'])
        for a in csv.DictReader(f):
            l,r,y=map(float,(a['left_px'],a['right_px'],a['top_px']));w.writerow([a['series'],a['span_index'],a['left_px'],a['right_px'],a['top_px'],f'{X(l):.9f}',f'{X(r):.9f}',f'{Y(y):.9f}',a['edge_status']])
    with data.open() as f: rows=list(csv.DictReader(f))
    rx=max(abs(PX(v)-p) for a in rows for v,p in [(float(a['ratio_left']),float(a['left_px'])),(float(a['ratio_right']),float(a['right_px']))]);ry=max(abs(PY(float(a['displayed_entries']))-float(a['top_px'])) for a in rows)
    tx=max(abs(PX(v)-p) for p,v in XT);ty=max(abs(PY(v)-p) for p,v in YT)
    assert len(rows)==6 and rx<1e-6 and ry<1e-6 and tx<=3 and ty<=3
    (out/'figure_10b_comparison.svg').write_text(comparison(rows,display,CROP))
    (out/'figure_10b_full_comparison.svg').write_text(comparison(rows,source,(0,0,*im.size)))
    print(json.dumps({'spans':len(rows),'max_x_tick_residual_px':tx,'max_y_tick_residual_px':ty,'max_roundtrip_px':max(rx,ry),'coordinate_allowance_px':3,'display_sha256':hashlib.sha256(display).hexdigest()}))
if __name__=='__main__':main()
