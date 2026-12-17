#!/usr/bin/env python3
"""Verify uploaded PDF and recover raw figure marker bounds and source crops.
Usage: python extract_ammosov_fig5_6.py original.pdf output_dir
"""
import sys, hashlib, csv
from pathlib import Path
import fitz
from PIL import Image
pdf,out=map(Path,sys.argv[1:])
assert hashlib.sha256(pdf.read_bytes()).hexdigest()=="bf71a0654da151cc41edf86d2345d443cf79e0b29508e0dcd67481e81fa7c6de"
(out/"figures").mkdir(parents=True,exist_ok=True)
(out/"raw").mkdir(parents=True,exist_ok=True)
spec=[[5,131,"avalanche","293.9384","311.9668"],[5,134,"avalanche","289.4311","306.3324"],[5,137,"avalanche","269.3751","278.6144"],[5,140,"streamer_B","245.4875","255.4028"],[5,141,"streamer_B","",""],[5,144,"streamer_B","240.0787","248.8669"],[5,147,"streamer_B","231.0650","239.6276"],[5,149,"streamer_B","","236.9232"],[5,151,"streamer_B","","237.1487"],[5,152,"streamer_B","",""],[5,155,"streamer_B","228.3607","238.9517"],[5,156,"streamer_A","",""],[5,157,"streamer_A","",""],[6,295,"streamer_B","631.1633",""],[6,298,"streamer_B","562.4299","577.0781"],[6,301,"streamer_B","534.7119","549.36"],[6,302,"streamer_B","",""],[6,303,"streamer_B","",""],[6,304,"streamer_B","",""],[6,306,"streamer_A","",""],[6,309,"streamer_A","593.0779","604.7961"],[6,312,"streamer_A","528.8528","552.2891"]]
with fitz.open(pdf) as doc:
 p=doc[11];d=p.get_drawings()
 assert len(d)==314
 assert [i for i,q in enumerate(d) if q["type"]=="f"]==[s[1] for s in spec]
 with (out/"raw/figures_5_6_marker_bounds.csv").open("w",newline="") as f:
  w=csv.writer(f,lineterminator="\n");w.writerow("figure,path_index,series,x0_pt,y0_pt,x1_pt,y1_pt,error_top_pt,error_bottom_pt".split(","))
  for n,i,s,t,b in spec:
   w.writerow([n,i,s,*[f"{v:.5f}" for v in d[i]["rect"]],t,b])
 for n,rect in [(5,(112,178,488,375)),(6,(112,490,488,687))]:
  pix=p.get_pixmap(matrix=fitz.Matrix(1,1),clip=fitz.Rect(*rect),colorspace=fitz.csGRAY,alpha=False)
  Image.frombytes("L",(pix.width,pix.height),pix.samples).save(out/f"figures/figure_{n}_source.png",optimize=True)
