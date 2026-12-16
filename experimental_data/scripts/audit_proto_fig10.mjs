#!/usr/bin/env node
// Phase 50: audit stored CSV, raw coordinates and embedded JPEG evidence.
// Run from any directory: node experimental_data/scripts/audit_proto_fig10.mjs
import {readFileSync} from "node:fs";
import {createHash} from "node:crypto";
import {fileURLToPath} from "node:url";
import {join} from "node:path";
function audit(panel,cal,raw,data,svg,source64){
  const check=(v,m)=>{if(!v)throw Error(panel+": "+m)};
  const parse=s=>{const [h,...r]=s.trim().split(/\r?\n/).map(x=>x.split(","));return r.map(a=>Object.fromEntries(h.map((k,i)=>[k,a[i]])))};
  const c=JSON.parse(cal),rr=parse(raw),dd=parse(data);
  const inverse=(v,a)=>a[0][0]+(v-a[0][1])*(a[1][0]-a[0][0])/(a[1][1]-a[0][1]);
  const ox=c.display_crop_xyxy?.[0]??0,oy=c.display_crop_xyxy?.[1]??0;
  check(rr.length===dd.length&&dd.length===(panel==="a"?19:6),"row count");
  let roundtrip=0,tickResidual=0,svgResidual=0;
  const expected=[];
  for(let i=0;i<dd.length;i++){
    const d=dd[i],r=rr[i];check(Object.keys(r).every(k=>r[k]===d[k]),"raw mismatch "+i);
    const l=inverse(+d.ratio_left,c.x_anchors),h=inverse(+d.ratio_right,c.x_anchors),y=inverse(+d.displayed_entries,c.y_anchors);
    check([l,h,y].every(Number.isFinite)&&h>l,"invalid span "+i);
    roundtrip=Math.max(roundtrip,Math.abs(l-d.left_px),Math.abs(h-d.right_px),Math.abs(y-d.top_px));
    expected.push([l-ox,y-oy,h-ox]);
  }
  for(const a of ["x","y"])for(const [p,v] of c[a+"_ticks"])tickResidual=Math.max(tickResidual,Math.abs(inverse(v,c[a+"_anchors"])-p));
  const embedded=svg.match(/data:image\/jpeg;base64,([A-Za-z0-9+/=\r\n]+)/)?.[1];
  check(embedded&&embedded.replace(/\s/g,"")===source64.replace(/\s/g,""),"embedded source differs");
  const segments=[...svg.matchAll(/M\s*([\d.-]+)[ ,]+([\d.-]+)\s*H\s*([\d.-]+)/g)].map(m=>m.slice(1).map(Number));
  check(segments.length===2*expected.length,"SVG segment count");
  segments.forEach((s,i)=>s.forEach((v,j)=>{svgResidual=Math.max(svgResidual,Math.abs(v-expected[i%expected.length][j]))}));
  check(roundtrip<1e-6&&svgResidual<1e-6&&tickResidual<=c.graphical_allowance_px,"coordinate tolerance");
  const allowance=a=>c.graphical_allowance_px*Math.abs((a[1][1]-a[0][1])/(a[1][0]-a[0][0]));
  return {panel,rows:dd.length,raw_matches:true,embedded_matches:true,svg_segments:segments.length,max_roundtrip_px:roundtrip,max_svg_residual_px:svgResidual,max_tick_residual_px:tickResidual,ratio_graphical_allowance:allowance(c.x_anchors),entries_graphical_allowance:allowance(c.y_anchors)};
}
const root=fileURLToPath(new URL("../proto_et_al_2022/",import.meta.url));
const read=(p)=>readFileSync(join(root,p));
const sha256=b=>createHash("sha256").update(b).digest("hex");
const out=[];
for(const panel of ["a","b"]){
 const n="figure_10"+panel;
 const cal=read(n+"_calibration.json").toString("utf8"),c=JSON.parse(cal);
 const src=read("figures/"+n+(panel==="a"?"_source.jpg":"_crop_display.jpg"));
 if(sha256(src)!==(c.native_jpeg_sha256 && panel==="a"?c.native_jpeg_sha256:c.display_sha256))throw Error("source SHA-256 mismatch");
 out.push(audit(panel,cal,read("raw/"+n+"_partial_pixels.csv").toString("utf8"),read("digitized/"+n+"_partial.csv").toString("utf8"),read("figures/"+n+"_comparison.svg").toString("utf8"),src.toString("base64")));
}
console.log(JSON.stringify(out,null,2));
