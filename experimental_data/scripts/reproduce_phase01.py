#!/usr/bin/env python3
"""Regenerate extracted coordinates and overlays from original PDFs; run with a local PDF root.
PDF files should be arranged as <root>/<paper_id>/original_paper.pdf, or original uploaded filenames.
Usage: python experimental_data/scripts/reproduce_phase01.py /path/to/experimental_data
Requires PyMuPDF. Does not change the source PDF.
"""
import csv, json, hashlib, pathlib, sys
import fitz
root=pathlib.Path(sys.argv[1])
repo=pathlib.Path(__file__).resolve().parents[1]
def bbox(rects):
    return fitz.Rect(min(r.x0 for r in rects),min(r.y0 for r in rects),max(r.x1 for r in rects),max(r.y1 for r in rects))
def vector_center(draws, row, m):
    index=row['pdf_path_index']
    if ':' in index:
        i,j=map(int,index.split(':')); pts=[p for it in draws[i]['items'][5*j:5*j+5] for p in it[1:]]
        r=fitz.Rect(min(p.x for p in pts),min(p.y for p in pts),max(p.x for p in pts),max(p.y for p in pts))
    else:
        i=int(index)
        n=4 if m['figure']=='5' and i>=68 else 1
        r=bbox([draws[k]['rect'] for k in range(i,i+n)])
    return (r.x0+r.x1)/2,(r.y0+r.y1)/2
for m in json.loads((repo/'phase01_manifest.json').read_text()):
    paper=m['paper_id']; f=m['figure']
    pdf=root/paper/'original_paper.pdf'
    if not pdf.exists(): pdf=root/m['source_filename']
    assert hashlib.sha256(pdf.read_bytes()).hexdigest()==m['source_sha256'],str(pdf)
    doc=fitz.open(pdf); p=doc[m['pdf_page_1based']-1]; draws=p.get_drawings()
    rows=list(csv.DictReader((repo/paper/'digitized'/f'figure_{f}_raw.csv').open()))
    assert len(rows)==m['point_count']
    new=fitz.open(); page=new.new_page(width=p.rect.width,height=p.rect.height)
    page.show_pdf_page(page.rect,doc,m['pdf_page_1based']-1)
    for row in rows:
        x,y=vector_center(draws,row,m)
        assert abs(x-float(row['pdf_x_pt']))<=.002 and abs(y-float(row['pdf_y_pt']))<=.002,(paper,f,row)
        page.draw_circle(fitz.Point(x,y),2.1,color=(1,0,0),width=.45,overlay=True)
    clip=fitz.Rect(m['crop_pdf_points']); out=root/paper/'validation'; out.mkdir(parents=True,exist_ok=True)
    page.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip).save(out/f'figure_{f}_overlay.png')
    out2=root/paper/'figures'; out2.mkdir(parents=True,exist_ok=True)
    p.get_pixmap(matrix=fitz.Matrix(3,3),clip=clip).save(out2/f'figure_{f}.png')
    print(paper,f,len(rows),'coordinates verified')
