#!/usr/bin/env python3
"""Verify selected PDF vector coordinates and regenerate source images/overlays.
Usage: python experimental_data/scripts/reproduce_phase02.py /path/to/experimental_data
Requires PyMuPDF. Originals are stored locally under <paper_id>/original_paper.pdf.
"""
import csv, json, hashlib, pathlib, sys
import fitz
root=pathlib.Path(sys.argv[1])
repo=pathlib.Path(__file__).resolve().parents[1]
def center(draw, f, idx):
    if ':' not in idx:
        r=draw[int(idx)]['rect']
        return (r.x0+r.x1)/2,(r.y0+r.y1)/2
    i,j=map(int,idx.split(':')); a=draw[i]['items']
    p=a[j][1] if j<len(a) else a[-1][2]
    return p.x,p.y
for m in json.loads((repo/'phase02_manifest.json').read_text()):
    paper=m['paper_id']; f=m['figure']
    pdf=root/paper/'original_paper.pdf'
    if not pdf.exists(): pdf=root/m['source_filename']
    assert hashlib.sha256(pdf.read_bytes()).hexdigest()==m['source_sha256']
    doc=fitz.open(pdf); p=doc[m['pdf_page_1based']-1]; d=p.get_drawings()
    rows=list(csv.DictReader((repo/paper/'digitized'/f'figure_{f}_raw.csv').open()))
    assert len(rows)==m['point_count']
    new=fitz.open(); page=new.new_page(width=p.rect.width,height=p.rect.height)
    page.show_pdf_page(page.rect,doc,m['pdf_page_1based']-1)
    for row in rows:
        x,y=center(d,f,row['pdf_path_index'])
        assert abs(x-float(row['pdf_x_pt']))<=.002 and abs(y-float(row['pdf_y_pt']))<=.002,(paper,f,row)
        page.draw_circle(fitz.Point(x,y),2.0,color=(1,0,0),width=.45,overlay=True)
    clip=fitz.Rect(m['crop_pdf_points'])
    for sub in ['figures','validation']: (root/paper/sub).mkdir(parents=True,exist_ok=True)
    p.get_pixmap(matrix=fitz.Matrix(4,4),clip=clip).save(root/paper/'figures'/f'figure_{f}.png')
    page.get_pixmap(matrix=fitz.Matrix(4,4),clip=clip).save(root/paper/'validation'/f'figure_{f}_overlay.png')
    print(paper,f,len(rows),'coordinates verified')
