#!/usr/bin/env python3
"""Extract the published Fig. 7 bitmap and reproduce manual pixel digitization.
Usage: python reproduce_naumann_fig7.py ORIGINAL.pdf OUTPUT_DIRECTORY
Dependencies: PyMuPDF, Pillow (tested locally). All pixel coordinates are zero-based.
"""
import argparse, csv, hashlib, io, json
from pathlib import Path
import fitz
from PIL import Image, ImageDraw

SOURCE_SHA = '9017e887f6f474f1f49b12721a641309ca814608bd324b84bb86861ed546c6f9'
# Manually inspected marker centres and horizontal cap centres in native raster.
# First marker cap endpoints not distinguishable; no zero errors inferred.
RAW = [(124,346,None,None),(225,309,299.5,318.5),(276,288,276.5,300),
       (326,244,224.5,263),(377,221,203.5,238.5),(428,167,143.5,190.5),
       (478,122.5,93.5,151.5),(529,79,45.5,112.5)]
X0,X1 = 73.5,580.0  # 0.10, 0.20 mm
Y0,Y1 = 387.0,10.5  # 0, 1100 fC
ALLOW_PX = 1.5

def reproduce(pdf, out):
    out.mkdir(parents=True,exist_ok=True)
    assert hashlib.sha256(pdf.read_bytes()).hexdigest()==SOURCE_SHA, 'unexpected source version'
    with fitz.open(pdf) as doc:
        image = Image.open(io.BytesIO(doc.extract_image(108)['image'])).convert('RGB')
        assert doc[7].get_images()[0][0]==108 and image.size==(626,460)
    source=out/'figure_7_source.png';image.save(source)
    def x(mm): return .10+(mm-X0)*.10/(X1-X0)
    def q(px): return (Y0-px)*1100/(Y0-Y1)
    rows=[]
    for i,(px,py,top,bottom) in enumerate(RAW,1):
        assert 0<=px<626 and 0<=py<460
        assert top is None or top<py<bottom
        rows.append(['naumann_et_al_2014-01','glass_1Hz',i,px,py,top,bottom,round(x(px),7),round(q(py),4),None if bottom is None else round(q(py)-q(bottom),4),None if top is None else round(q(top)-q(py),4),round(ALLOW_PX*.1/(X1-X0),7),round(ALLOW_PX*1100/(Y0-Y1),4)])
    assert len(rows)==8 and all(rows[i][7]>rows[i-1][7] for i in range(1,len(rows)))
    with (out/'figure_7_charge_vs_focus.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n'); w.writerow(['dataset_id','series_id','point_index','x_px','y_px','upper_cap_y_px','lower_cap_y_px','focus_position_mm','induced_charge_fC','reported_error_minus_fC','reported_error_plus_fC','x_graphical_allowance_mm','y_graphical_allowance_fC']);w.writerows(rows)
    overlay=image.copy(); d=ImageDraw.Draw(overlay)
    for px,py,top,bottom in RAW:
        d.ellipse((px-7,py-7,px+7,py+7),outline=(0,140,220),width=2)
        if top is not None:
            for yy in (top,bottom): d.line((px-9,yy,px+9,yy),fill=(0,140,220),width=1)
    overlay.save(out/'figure_7_overlay.png')
    metadata={'source_sha256':SOURCE_SHA,'page_index':7,'image_xref':108,'native_size_px':[626,460],'x_calibration':[[X0,.10],[X1,.20]],'y_calibration':[[Y0,0],[Y1,1100]],'graphical_allowance_px':ALLOW_PX,'allowance_note':'manual coordinate allowance, not statistical uncertainty','artifacts_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (source,out/'figure_7_overlay.png',out/'figure_7_charge_vs_focus.csv')}}
    (out/'figure_7_calibration.json').write_text(json.dumps(metadata,indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('pdf',type=Path);p.add_argument('output',type=Path);a=p.parse_args();reproduce(a.pdf,a.output)
