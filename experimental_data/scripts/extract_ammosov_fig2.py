#!/usr/bin/env python3
"""Verify exact uploaded PDF and recover marker bounds and source crop. PyMuPDF and Pillow.
Usage: python extract_ammosov_fig2.py ORIGINAL.pdf OUTPUT_DIRECTORY
Then run reproduce_ammosov_fig2.mjs in the repository.
"""
import csv, hashlib, sys
from pathlib import Path
import fitz
from PIL import Image
pdf, out = map(Path, sys.argv[1:])
assert hashlib.sha256(pdf.read_bytes()).hexdigest() == 'bf71a0654da151cc41edf86d2345d443cf79e0b29508e0dcd67481e81fa7c6de'
(out/'raw').mkdir(parents=True,exist_ok=True)
(out/'figures').mkdir(parents=True,exist_ok=True)
with fitz.open(pdf) as doc:
    page = doc[8]
    drawings = page.get_drawings()
    assert len(drawings)==97
    assert [i for i,d in enumerate(drawings) if d['type']=='f']==list(range(88,97))
    with (out/'raw/figure_2_marker_bounds.csv').open('w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['path_index','x0_pt','y0_pt','x1_pt','y1_pt'])
        for i in range(96,87,-1):
            d=drawings[i]
            assert d['fill']==(0.,0.,0.) and len(d['items'])==4
            writer.writerow([i,*[f'{v:.6f}' for v in d['rect']]])
    pix=page.get_pixmap(matrix=fitz.Matrix(1,1),clip=fitz.Rect(112,263,488,542),colorspace=fitz.csGRAY,alpha=False)
    assert (pix.width,pix.height)==(376,279)
    im=Image.frombytes('L',(pix.width,pix.height),pix.samples)
    im.save(out/'figures/figure_2_source.png',optimize=True)
