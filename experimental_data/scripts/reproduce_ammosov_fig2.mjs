// Phase 42: calibrate raw PDF vector bounds, then reconstruct from final CSV.
import {readFileSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
function generate(raw,cal){
 const parse=s=>s.trim().split(/\r?\n/).slice(1).map(l=>l.split(",").map(Number));
 const [[x0,xv0],[x1,xv1]]=cal.x_axis.anchors,[[y0,yv0],[y1,yv1]]=cal.y_axis.anchors;
 const conv=(p,p0,v0,p1,v1)=>10**(Math.log10(v0)+(p-p0)*(Math.log10(v1)-Math.log10(v0))/(p1-p0));
 const inv=(v,p0,v0,p1,v1)=>p0+(Math.log10(v)-Math.log10(v0))*(p1-p0)/(Math.log10(v1)-Math.log10(v0));
 const dist=(x,y,[ax,ay],[bx,by])=>{let dx=bx-ax,dy=by-ay,t=Math.max(0,Math.min(1,((x-ax)*dx+(y-ay)*dy)/(dx*dx+dy*dy)));return Math.hypot(x-ax-t*dx,y-ay-t*dy)};
 let maxGuide=0,maxRound=0;const points=parse(raw).map(([id,l,t,r,b])=>{
  const x=(l+r)/2,y=(t+b)/2,xx=conv(x,x0,xv0,x1,xv1),yy=conv(y,y0,yv0,y1,yv1);
  const sx=Math.abs(x-x1)<cal.boundary_snap_pt,sy=Math.abs(y-y0)<cal.boundary_snap_pt;
  const X=sx?1:xx,Y=sy?1:yy;
  maxGuide=Math.max(maxGuide,Math.min(...cal.guide_vertices.slice(1).map((v,i)=>dist(x,y,cal.guide_vertices[i],v))));
  maxRound=Math.max(maxRound,Math.abs(inv(X,x0,xv0,x1,xv1)-x),Math.abs(inv(Y,y0,yv0,y1,yv1)-y));
  if(!(X>0&&X<=1&&Y>0&&Y<=1))throw Error("out of range");
  return ["ammosov_et_al_2002-04",id,x.toFixed(7),y.toFixed(7),xx.toPrecision(10),yy.toPrecision(10),X.toPrecision(10),Y.toPrecision(10),Number(sx),Number(sy),"","",cal.coordinate_allowance_pt];
 });
 if(points.length!==9||new Set(points.map(r=>r[1])).size!==9||points.some((r,i)=>i>0&&(+r[6]<=+points[i-1][6]||+r[7]<+points[i-1][7]))||maxGuide>.01||maxRound>.01)throw Error("unexpected geometry");
 const tickResidual=Math.max(...cal.y_axis.additional_ticks.map(([p,v])=>Math.abs(p-inv(v,y0,yv0,y1,yv1))));if(tickResidual>.01)throw Error("tick calibration");
 return {csv:"dataset_id,path_index,x_pt,y_pt,relative_intensity_raw,detection_probability_raw,relative_intensity,detection_probability,x_boundary_snapped,y_boundary_snapped,reported_uncertainty_minus,reported_uncertainty_plus,coordinate_allowance_pt\n"+points.map(r=>r.join(",")).join("\n")+"\n",checks:{marker_count:9,unit_plateau_count:points.filter(r=>+r[7]===1).length,max_guide_distance_pt:maxGuide,max_coordinate_roundtrip_pt:maxRound,intermediate_tick_residual_pt:tickResidual,statistical_errors_reported:false}};
}
function comparison(csv,cal,source64){
 const lines=csv.trim().split(/\r?\n/);const cols=lines.shift().split(",");const rows=lines.map(l=>Object.fromEntries(l.split(",").map((v,i)=>[cols[i],v])));
 const [[x0,xv0],[x1,xv1]]=cal.x_axis.anchors,[[y0,yv0],[y1,yv1]]=cal.y_axis.anchors;const [cx,cy]=cal.source_render.crop_pt;
 const inv=(v,p0,v0,p1,v1)=>p0+(Math.log10(v)-Math.log10(v0))*(p1-p0)/(Math.log10(v1)-Math.log10(v0));
 const x=v=>inv(v,x0,xv0,x1,xv1)-cx,y=v=>inv(v,y0,yv0,y1,yv1)-cy;
 const f=v=>Number(v).toFixed(4),text=(x,y,s,size=13,anchor="middle",extra="")=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" ${extra}>${s}</text>`,line=(x1,y1,x2,y2,stroke="#263238",width=.8)=>`<line x1="${f(x1)}" y1="${f(y1)}" x2="${f(x2)}" y2="${f(y2)}" stroke="${stroke}" stroke-width="${width}"/>`;
 const marks=rows.map(r=>`<circle cx="${f(x(+r.relative_intensity))}" cy="${f(y(+r.detection_probability))}" r="5.2" stroke="#0079a8" stroke-width="1.5" fill="none"/>`).join("");
 const [l,t,r,b]=cal.plot_bounds_pt.map((v,i)=>v-(i%2===0?cx:cy));
 let axes=`<rect x="${f(l)}" y="${f(t)}" width="${f(r-l)}" height="${f(b-t)}" fill="none" stroke="#263238" stroke-width=".8"/>`;
 for(const v of [.05,.1,.2,.5,1]){axes+=line(x(v),b,x(v),b-7)+text(x(v),b+17,String(v),10);}
 for(const v of [.001,.01,.1,1])axes+=line(l,y(v),l+7,y(v))+text(l-8,y(v)+3,String(v),10,"end");
 axes+=text((l+r)/2,264,"Relative laser intensity I/I0",12)+text(12,(t+b)/2,"Detection probability",12,"middle",`transform="rotate(-90 12 ${(t+b)/2})"`);
 const W=376,H=279,panel=(i,title,body)=>`<g transform="translate(${12+i*(W+16)} 64)">${text(W/2,-14,title,16)}${body}</g>`,source=`<use href="#source" xlink:href="#source"/>`;
 return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1184" height="390" viewBox="0 0 1184 390" font-family="DejaVu Sans,Arial,sans-serif" fill="#19242c"><rect width="100%" height="100%" fill="white"/><defs><image id="source" width="${W}" height="${H}" xlink:href="data:image/png;base64,${source64}"/></defs>${text(592,23,"Ammosov et al. (2002), Figure 2 | UV laser detection probability at 7.8 kV",20)}${panel(0,"Original PDF figure crop",source)}${panel(1,"Reconstruction from numerical CSV",axes+marks)}${panel(2,"CSV values superimposed",source+marks)}${text(12,363,"Nine vector markers. Logarithmic axes. Blue rings: extracted points; connecting guide not treated as data.",13,"start")}${text(12,380,"Source: arXiv:hep-ex/0204026v1, p. 9; unthresholded 72 dpi grayscale crop. Statistical errors not reported.",12,"start")}</svg>\n`;
}
const d=resolve(dirname(fileURLToPath(import.meta.url)),'../ammosov_et_al_2002');
const read=p=>readFileSync(resolve(d,p),'utf8');
const cal=JSON.parse(read('figure_2_calibration.json'));
const result=generate(read('raw/figure_2_marker_bounds.csv'),cal);
const csv='digitized/figure_2_detection_probability.csv';
writeFileSync(resolve(d,csv),result.csv);
writeFileSync(resolve(d,'figure_2_checks.json'),JSON.stringify(result.checks,null,2)+'\n');
writeFileSync(resolve(d,'figures/figure_2_comparison.svg'),comparison(read(csv),cal,readFileSync(resolve(d,'figures/figure_2_source.png')).toString('base64')));
console.log(result.checks);
