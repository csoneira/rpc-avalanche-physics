#!/usr/bin/env python3
"""Regenerate all Phase 02 numerical CSV files from recorded vector coordinates."""
import csv, json, pathlib, math
root=pathlib.Path(__file__).resolve().parents[1]
def convert(c,log,x,y):
    x0,x1,a,b,y0,y1,d,e=c
    Y=d+(y-y0)*(e-d)/(y1-y0)
    return a+(x-x0)*(b-a)/(x1-x0),10**Y if log else Y
def fmt(x): return format(x,'.8g')
for m in json.loads((root/'phase02_manifest.json').read_text()):
    f=m['figure']; base=root/m['paper_id']/'digitized'
    c=m['axis_calibration']; log=m['y_log10']; xq=m['x_quantity']; yq=m['y_quantity']
    raw=list(csv.DictReader((base/f'figure_{f}_raw.csv').open()))
    assert len(raw)==m['point_count']
    rows=[]
    for a in raw:
        x=float(a['pdf_x_pt']); y=float(a['pdf_y_pt']); u,v=convert(c,log,x,y)
        dx=abs(convert(c,log,x+m['x_bound_pt'],y)[0]-u)
        dy=max(abs(convert(c,log,x,y+t)[1]-v) for t in [-m['y_bound_pt'],m['y_bound_pt']])
        low=fmt(max(0,v-convert(c,log,x,float(a['error_bottom_pt']))[1])) if a['error_bottom_pt'] else ''
        high=fmt(max(0,convert(c,log,x,float(a['error_top_pt']))[1]-v)) if a['error_top_pt'] else ''
        assert all(math.isfinite(z) for z in [u,v,dx,dy])
        rows.append([m['dataset_id'],f,a['series_id'],a['point_index'],a['pdf_path_index'],a['pdf_x_pt'],a['pdf_y_pt'],fmt(u),fmt(v),low,high,fmt(dx),fmt(dy)])
    with (base/f'figure_{f}.csv').open('w',newline='') as out:
        w=csv.writer(out,lineterminator='\n');w.writerow(['dataset_id','panel','series_id','point_index','pdf_path_index','pdf_x_pt','pdf_y_pt',xq,yq,'y_err_minus_as_plotted','y_err_plus_as_plotted','x_digitization_bound','y_digitization_bound']);w.writerows(rows)
    print(m['paper_id'],f,len(rows))
