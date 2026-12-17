#!/usr/bin/env python3
"""Reproduce Proto et al. Figure 10a selected trace and comparison.
Usage: python reproduce.py original.pdf output_dir
Manual raster picks are explicitly retained; nominal grid spans do not assert original histogram binning.
"""
import sys, csv, io, json, hashlib, base64
from pathlib import Path
import fitz
from PIL import Image

def git(b): return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def sha(b): return hashlib.sha256(b).hexdigest()
def run(pdf,out):
 out.mkdir(parents=True,exist_ok=True)
 assert sha(pdf.read_bytes())=='ef0549aa0e1dfb230d652fd5667e60115eedd049a17e44d9b124e04e5579161a'
 with fitz.open(pdf) as doc:
  assert 242 in [x[0] for x in doc[14].get_images()]
  source=doc.extract_image(242)['image']
 assert sha(source)=='12cdeb13b62f5d9deb9d40141f52ca3ca08dcc4372251362899069d056e1fa5c'
 assert Image.open(io.BytesIO(source)).size==(995,675)
 # Span edges follow visibly regular step spacing; internal flat-span edges are analyst-assigned.
 edges=[193.5,231,269,306.5,344.5,382.5,420.5,458.5,496.5,533.5,571.5,609,647,685,723,761,798.5,836,874]
 ys=[562.5,547.5,530,504.5,504.5,505.5,534.5,535.5,542.5,554.5,559.5,567.5,566,568,573,572,574,573]
 raw=[('avalanche',i,l,r,y,'nominal_step_grid') for i,(l,r,y) in enumerate(zip(edges,edges[1:],ys))]+[('streamer',0,154.5,193.5,90.5,'visible_step_edges')]
 # Baseline/tick centers chosen from source; axes linear.
 cal={'source_file':pdf.name,'pdf_sha256':sha(pdf.read_bytes()),'page_index':14,'printed_page':14,'figure':'10(a)','image_xref':242,'native_dimensions':[995,675],'native_jpeg_sha256':sha(source),'source_git_blob':git(source),'x_anchors':[[117.5,0],[843.5,20]],'y_anchors':[[578.5,0],[90.5,800]],'x_ticks':[[190,2],[262.5,4],[335.5,6],[408,8],[480.5,10],[553.5,12],[626,14],[698.5,16],[771.5,18]],'y_ticks':[[517.5,100],[456.5,200],[395.5,300],[334.5,400],[273.5,500],[212.5,600],[151.5,700]],'graphical_allowance_px':3,'note':'Manual source trace picks. Red spans follow nominal grid; internal edges on equal-height plateaus are not separately resolved. No integer counts or original binning inferred. Red below x=193.5, other blue spans, black trace and other panels unresolved.'}
 def encode(rows,header):
  b=io.StringIO(); w=csv.writer(b,lineterminator='\n');w.writerow(header);w.writerows(rows);return b.getvalue()
 rawcsv=encode(raw,['series','span_index','left_px','right_px','top_px','edge_status'])
 x=lambda p:(p-117.5)*20/726
 y=lambda p:(578.5-p)*800/488
 X=lambda q:117.5+q*726/20
 Y=lambda n:578.5-n*488/800
 csvtext=encode([(*r[:5],f'{x(r[2]):.9f}',f'{x(r[3]):.9f}',f'{y(r[4]):.9f}',r[5]) for r in raw],['series','span_index','left_px','right_px','top_px','ratio_left','ratio_right','displayed_entries','edge_status'])
 # Render solely from final calibrated CSV.
 pts=list(csv.DictReader(io.StringIO(csvtext))); path={}; residual=0
 for r in pts:
  s=r['series']; l=X(float(r['ratio_left'])); rr=X(float(r['ratio_right'])); h=Y(float(r['displayed_entries']))
  residual=max(residual,abs(l-float(r['left_px'])),abs(rr-float(r['right_px'])),abs(h-float(r['top_px'])))
  path[s]=path.get(s,'')+f'M{l:.5f} {h:.5f}H{rr:.5f}'
 tick=max([abs(X(v)-p) for p,v in cal['x_ticks']]+[abs(Y(v)-p) for p,v in cal['y_ticks']]);assert tick<=3 and residual<1e-5
 # Full native panel with labels, not a crop. Distinct stroke colours for CSV overlays.
 src64=base64.b64encode(source).decode(); marks=''.join(f'<path d="{d}" stroke="{c}" stroke-width="3" fill="none"/>' for d,c in [(path['avalanche'],'#00804b'),(path['streamer'],'#e08a00')])
 axes='<rect x="117.5" y="67" width="756.5" height="511.5" stroke="#333" fill="none" stroke-width="2"/>'
 for v in range(0,21,2): axes+=f'<text x="{X(v):.3f}" y="605" font-size="20" text-anchor="middle">{v}</text>'
 for v in range(0,801,100): axes+=f'<text x="108" y="{Y(v)+6:.3f}" font-size="20" text-anchor="end">{v}</text>'
 axes+='<text x="495" y="647" text-anchor="middle" font-size="23">Ionic / prompt charge</text><text x="38" y="330" transform="rotate(-90 38 330)" text-anchor="middle" font-size="23">Displayed entries</text>'
 im='<use xlink:href="#source"/>'
 panel=lambda i,title,body:f'<g transform="translate({20+i*1015} 92)"><text x="497.5" y="-15" font-size="28" text-anchor="middle">{title}</text>{body}</g>'
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="3065" height="860" viewBox="0 0 3065 860" font-family="Arial,sans-serif" fill="#222"><rect width="100%" height="100%" fill="white"/><defs><image id="source" width="995" height="675" xlink:href="data:image/jpeg;base64,{src64}"/></defs><text x="1532.5" y="35" text-anchor="middle" font-size="32">Proto et al. (2022), Figure 10(a): 0% Cl-HFO | partial extraction</text>{panel(0,"Original native JPEG",im)}{panel(1,"Reconstruction from final CSV",axes+marks)}{panel(2,"Final CSV superimposed",im+marks)}<text x="20" y="800" font-size="24">Green: selected avalanche spans. Orange: one resolved streamer span. Unresolved regions omitted, not zero.</text><text x="20" y="835" font-size="22">Nominal red span boundaries are not verified original bins; displayed heights are not integer event counts. Independent review pending.</text></svg>\n'
 checks={'avalanche_spans':18,'streamer_spans':1,'max_roundtrip_px':residual,'max_intermediate_tick_residual_px':tick,'coordinate_allowance_px':3,'independent_review':False}
 files={'figures/figure_10a_source.jpg':source,'figures/figure_10a_comparison.svg':svg.encode(),'raw/figure_10a_partial_pixels.csv':rawcsv.encode(),'digitized/figure_10a_partial.csv':csvtext.encode(),'figure_10a_calibration.json':(json.dumps(cal,indent=2)+'\n').encode(),'figure_10a_checks.json':(json.dumps(checks,indent=2)+'\n').encode()}
 for k,b in files.items():
  p=out/k;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 print(checks)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
