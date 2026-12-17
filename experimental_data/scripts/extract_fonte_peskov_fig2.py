#!/usr/bin/env python3
"""Verify supplied source and reproduce Figure 2 numerical and raw geometry files.
Usage: python extract_fonte_peskov_fig2.py ORIGINAL.pdf OUTPUT_DIRECTORY
Dependencies: PyMuPDF, Pillow. OUTPUT_DIRECTORY is a scratch directory.
"""
import sys, fitz, hashlib, csv, json, base64, io, struct
from pathlib import Path
from PIL import Image
pdf=Path(sys.argv[1]); out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=='5bfdf1c874ad36f14ea69f9ff60d313e1b32fd3647c55b16c83ef70e840f3f13'
p=fitz.open(pdf)[7];ds=p.get_drawings();assert len(ds)==52
raw={}
def git(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
expected={'observed':'9b6d710691ef292f804bc55ff4a0f2975da6507d','convolution':'6f05f05cc0d2f44d6310fa462a7b33aec0ccc797'}
for k,i,count in [('observed',49,68),('convolution',50,236)]:
 a=ds[i]['items'];pts=[a[0][1]]+[q[2] for q in a];assert all(q[0]=='l' and q[1]==pts[j] for j,q in enumerate(a));g=[(round(v.x/.24),round((v.y-.08)/.24)) for v in pts];res=max(max(abs(v.x-x*.24),abs(v.y-y*.24-.08)) for v,(x,y) in zip(pts,g));assert res<.0001
 raw[k]={'path_index':i,'vertices_base64':base64.b64encode(b''.join(struct.pack('>HH',*v) for v in g)).decode(),'vertices':len(g)}
 rows=[]
 for j,((x,y),(xx,yy)) in enumerate(zip(g,g[1:])):
  if x==xx:assert y!=yy;continue
  assert xx>x and y==yy
  l=x*.24;r=xx*.24;h=y*.24+.08
  rows.append([k,i,j,f'{l:.2f}',f'{r:.2f}',f'{h:.2f}',f'{(l-159.12)*4/324.72:.9f}',f'{(r-159.12)*4/324.72:.9f}',f'{(295.04-h)*700/192.48:.9f}'])
 assert len(rows)==count
 s=io.StringIO();w=csv.writer(s,lineterminator='\n');w.writerow(['series','path_index','segment_index','x_left_pt','x_right_pt','y_pt','charge_left_pC','charge_right_pC','displayed_events_per_20fC']);w.writerows(rows);data=s.getvalue().encode();assert git(data)==expected[k];(out/f'figure_2_{k}.csv').write_bytes(data)
pix=p.get_pixmap(matrix=fitz.Matrix(1,1),clip=fitz.Rect(103,91,493,334),colorspace=fitz.csGRAY,alpha=False); im=Image.frombytes('L',(pix.width,pix.height),pix.samples);b=io.BytesIO();im.save(b,format='PNG',optimize=True);data=b.getvalue();assert git(data)=='883b96e2493c65a4ae728c9ec13758c874659c09';(out/'figure_2_source.png').write_bytes(data)
(out/'figure_2_vector_paths.json').write_text(json.dumps({'encoding':'big-endian pairs of uint16; x=0.24*gx, y=0.24*gy+0.08 PDF pt','paths':raw},indent=2)+'\n')
print('Source crop and both numerical CSV hashes match.')
