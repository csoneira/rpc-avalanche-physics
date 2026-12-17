#!/usr/bin/env python3
"""Verify Phase 03 raw coordinates against exact original PDFs and render source overlays.
Usage: python experimental_data/scripts/reproduce_phase03.py PDF_DIRECTORY OUTPUT_DIRECTORY
PDF_DIRECTORY contains paper_id/original_paper.pdf or original upload filenames.
Requires PyMuPDF. Does not require the repository's original PDFs to be online.
"""
import csv, json, hashlib, sys, pathlib, math
import fitz
repo=pathlib.Path(__file__).resolve().parents[1]
src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2])
def load(paper,cal):
    meta=json.loads((repo/paper/'metadata.json').read_text())
    p=src/paper/'original_paper.pdf'
    if not p.exists(): p=src/meta['pdf_intake']['original_upload_name']
    assert hashlib.sha256(p.read_bytes()).hexdigest()==cal['source_sha256'],str(p)
    return fitz.open(p)
def render(d,paper,cal,name,marks):
    p=d[cal['pdf_page_1based']-1]; clip=fitz.Rect(cal['crop_pdf_points'])
    new=fitz.open(); q=new.new_page(width=p.rect.width,height=p.rect.height)
    q.show_pdf_page(q.rect,d,cal['pdf_page_1based']-1)
    for a,b in marks:
        if a==b: q.draw_circle(fitz.Point(a),1.8,color=(1,0,0),width=.45,overlay=True)
        else: q.draw_line(fitz.Point(a),fitz.Point(b),color=(1,0,0),width=.4,overlay=True)
    for sub in ['figures','validation']: (out/paper/sub).mkdir(parents=True,exist_ok=True)
    p.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip).save(out/paper/'figures'/f'{name}_source.png')
    q.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip).save(out/paper/'validation'/f'{name}_overlay.png')
def near(a,b,tol=0.001):
    assert abs(float(a)-float(b))<=tol,(a,b,tol)
paper='fonte_peskov_2002'
cal=json.loads((repo/paper/'scripts/figure_3_calibration.json').read_text())
d=load(paper,cal); draws=d[cal['pdf_page_1based']-1].get_drawings()
rows=list(csv.DictReader((repo/paper/'digitized/figure_3_raw.csv').open()))
physical=list(csv.DictReader((repo/paper/'digitized/figure_3_trace_intervals.csv').open()))
assert len(rows)==len(physical)==cal['interval_count']
by_path={i:[] for panel in cal['panels'] for i in panel[0]}
for a,b in zip(rows,physical):
    assert a['pdf_path_index']==b['pdf_path_index'] and a['segment_index']==b['segment_index']
    by_path[int(a['pdf_path_index'])].append((a,b))
marks=[]
for ids,gas,gap,left,x0,xmax,qmax,y0,dec,vs,es in cal['panels']:
    for i in ids:
        seg=[(a,b) for typ,a,b in draws[i]['items'] if b.x-a.x>.1]
        assert len(seg)==len(by_path[i])
        for j,((a,b),(raw,v)) in enumerate(zip(seg,by_path[i])):
            near(a.y,b.y); near(a.x,raw['x_left_pt']); near(b.x,raw['x_right_pt']); near(a.y,raw['y_pt'])
            assert int(raw['segment_index'])==j
            assert round((b.x-a.x)/.24)==int(raw['width_grid_units'])
            h=round((y0-a.y)/.24); assert h==int(raw['height_grid_units'])
            log=h*.24*dec/125.52
            near(v['log10_displayed_counts_per_bin'],log,1e-6)
            near(v['charge_left_pC'],(float(raw['x_left_pt'])-x0)*qmax/(xmax-x0),1e-6)
            near(v['charge_right_pC'],(float(raw['x_right_pt'])-x0)*qmax/(xmax-x0),1e-6)
            assert int(v['at_log_floor_ambiguous'])==int(h==0)
            marks.append(((a.x,a.y),(b.x,b.y)))
render(d,paper,cal,'figure_3',marks); print(paper,len(rows),'verified')
paper='stocco_et_al_2024'
cal=json.loads((repo/paper/'scripts/figure_5_sst_calibration.json').read_text())
d=load(paper,cal); draws=d[cal['pdf_page_1based']-1].get_drawings()
rows=list(csv.DictReader((repo/paper/'digitized/figure_5_sst_raw.csv').open()))
assert len(rows)==13
marks=[]
for row,i,j in zip(rows,cal['marker_paths'],cal['errorbar_paths']):
    r=draws[i]['rect']; b=draws[j]['rect']; x=(r.x0+r.x1)/2; y=(r.y0+r.y1)/2
    near(x,row['x_pt'],.001);near(y,row['y_pt'],.001)
    near(b.y0,row['error_top_pt'],.011);near(b.y1,row['error_bottom_pt'],.011)
    assert abs(y-(b.y0+b.y1)/2)<.01
    marks.append(((x,y),(x,y)))
render(d,paper,cal,'figure_5_sst',marks);print(paper,len(rows),'verified')
# Tables are direct transcriptions, not digitized graphical points.
# Review against the actual PDF table crops rather than assuming unreported uncertainty.
paper='proto_et_al_2022'
cal=json.loads((repo/paper/'scripts/tables_1_2_4_5_manifest.json').read_text())
d=load(paper,cal)
for n,clip,name in [(5,(50,42,550,350),'tables_1_2'),(17,(50,40,550,550),'tables_4_5')]:
    p=out/paper/'figures';p.mkdir(parents=True,exist_ok=True)
    d[n-1].get_pixmap(matrix=fitz.Matrix(3,3),clip=fitz.Rect(clip)).save(p/f'{name}_source.png')
print('Source table crops regenerated for manual verification.')
