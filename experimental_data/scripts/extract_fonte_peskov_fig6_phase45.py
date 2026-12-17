import fitz,collections,struct,base64,json,hashlib,io,csv,sys
from pathlib import Path
from PIL import Image
pdf=Path(sys.argv[1]); out=Path(sys.argv[2]); out.mkdir(parents=True,exist_ok=True)
sha=lambda b:hashlib.sha256(b).hexdigest()
git=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
assert sha(pdf.read_bytes())=='5bfdf1c874ad36f14ea69f9ff60d313e1b32fd3647c55b16c83ef70e840f3f13'
# tick positions from vector path bounding boxes, labels verified from original PDF page
panels={'isobutane01':('Isobutane',.1,911,1867,902,905,905,911,[0,.5,1],[0,.2,.4,.6,.8,1],[241,92,370,251]),'isobutane03':('Isobutane',.3,2866,3824,2855,2859,2859,2866,[0,2,4,6],[0,1,2,3,4,5,6],[241,252,370,420]),'standard03':('Standard RPC mixture',.3,3836,4808,3827,3831,3831,3836,[0,2,4,6],[0,.5,1,1.5,2],[374,250,506,420]),'methane03':('Methane',.3,4822,5757,4811,4815,4815,4822,[0,2,4,6],[0,.5,1,1.5,2,2.5,3],[101,252,241,420])}
result={'pdf_sha256':sha(pdf.read_bytes()),'page_index':11,'panels':{}}
with fitz.open(pdf) as doc:
 p=doc[11];d=p.get_drawings();assert len(d)==5757
 for key,(gas,gap,a,b,xa,xb,ya,yb,xv,yv,crop) in panels.items():
  counts=collections.Counter();maxres=0
  for q in d[a:b]:
   assert q['type']=='f' and len(q['items'])==4
   r=q['rect'];x=(r.x0+r.x1)/2;y=(r.y0+r.y1)/2;gx=round(x/.12);gy=round((y-.08)/.12);maxres=max(maxres,abs(x-gx*.12),abs(y-gy*.12-.08));counts[gx,gy]+=1
  assert maxres<.0001
  x0=min(x for x,y in counts);y0=min(y for x,y in counts)
  raw=b''.join(struct.pack('>I',((x-x0)<<20)|((y-y0)<<10)|n) for (x,y),n in sorted(counts.items()))
  xt=[[(q['rect'].x0+q['rect'].x1)/2,v] for q,v in zip(d[xa:xb],xv)];yt=[[(q['rect'].y0+q['rect'].y1)/2,v] for q,v in zip(d[ya:yb],yv)]
  # round tick coordinates to actual PDF lattice, with half-tick centering where strokes slant
  xt=[[round(x,2),v] for x,v in xt];yt=[[round(y,2),v] for y,v in yt]
  def res(t):
   (p0,v0),(p1,v1)=t[0],t[-1];return max(abs(q-(p0+(v-v0)*(p1-p0)/(v1-v0))) for q,v in t)
  allowance=max(.4,round(max(res(xt),res(yt))+.12,2))
  pix=p.get_pixmap(matrix=fitz.Matrix(1,1),clip=fitz.Rect(*crop),colorspace=fitz.csGRAY,alpha=False);im=Image.frombytes('L',(pix.width,pix.height),pix.samples);buf=io.BytesIO();im.save(buf,format='PNG',optimize=True);png=buf.getvalue();(out/f'{key}_source.png').write_bytes(png)
  # independent CSV generation locally, exact formatting for check
  def v(p,t):
   (a,b),(c,d)=t[0],t[-1];return b+(p-a)*(d-b)/(c-a)
  csvtext='panel,x_grid_index,y_grid_index,x_pt,y_pt,total_signal_charge_pC,fast_signal_charge_arb_units,vector_marker_multiplicity\n'+''.join(f'{key},{x},{y},{x*.12:.2f},{y*.12+.08:.2f},{v(x*.12,xt):.9f},{v(y*.12+.08,yt):.9f},{n}\n' for (x,y),n in sorted(counts.items()))
  (out/f'{key}.csv').write_text(csvtext)
  result['panels'][key]={'gas':gas,'gap_mm':gap,'path_range':[a,b],'min_grid':[x0,y0],'unique':len(counts),'paths':sum(counts.values()),'x_ticks':xt,'y_ticks':yt,'crop':crop,'axis_paths':[xa,xb,ya,yb],'coordinate_allowance_pt':allowance,'max_grid_residual_pt':maxres,'x_tick_residual_pt':res(xt),'y_tick_residual_pt':res(yt),'png_sha256':sha(png),'png_git_blob':git(png),'csv_git_blob':git(csvtext.encode()),'packed':base64.b64encode(raw).decode(),'source_png':base64.b64encode(png).decode()}
(out/'transfer.json').write_text(json.dumps(result,separators=(',',':')))
print('transfer bytes', (out/'transfer.json').stat().st_size)
for k,c in result['panels'].items():print(k,{a:b for a,b in c.items() if a not in ('packed','source_png')},'payload lengths',len(c['packed']),len(c['source_png']))
