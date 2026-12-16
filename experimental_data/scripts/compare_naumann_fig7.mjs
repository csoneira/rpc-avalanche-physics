// Generate self-contained comparison SVG from the final CSV (no raw marker coordinates used for plotting).
import { readFileSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
function makeComparison(source64,csv,cal,label) {
 const lines=csv.trim().split(/\r?\n/);const fields=lines.shift().split(",");
 const rows=lines.map(l=>Object.fromEntries(l.split(",").map((v,i)=>[fields[i],v===""?null:v])));
 const [w,h]=cal.native_size_px,[[x0,a],[x1,b]]=cal.x_calibration,[[y0,c],[y1,d]]=cal.y_calibration;
 const x=v=>x0+(v-a)*(x1-x0)/(b-a), y=v=>y0+(v-c)*(y1-y0)/(d-c);
 const f=v=>Number(v).toFixed(4), esc=s=>s.replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/"/g,"&quot;");
 const line=(x1,y1,x2,y2,stroke="#1d2730",width=1.5)=>`<line x1="${f(x1)}" y1="${f(y1)}" x2="${f(x2)}" y2="${f(y2)}" stroke="${stroke}" stroke-width="${width}"/>`;
 const txt=(x,y,s,size=16,anchor="middle",extra="")=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" ${extra}>${esc(s)}</text>`;
 let maxDx=0,maxDy=0,maxCap=0;
 const marks=rows.map(r=>{const X=x(+r.focus_position_mm),Y=y(+r.induced_charge_fC);
 maxDx=Math.max(maxDx,Math.abs(X- +r.x_px));maxDy=Math.max(maxDy,Math.abs(Y- +r.y_px));
 let bars="";
 if(r.reported_error_minus_fC!==null&&r.reported_error_plus_fC!==null){const t=y(+r.induced_charge_fC+ +r.reported_error_plus_fC),bb=y(+r.induced_charge_fC- +r.reported_error_minus_fC);maxCap=Math.max(maxCap,Math.abs(t- +r.upper_cap_y_px),Math.abs(bb- +r.lower_cap_y_px));bars=line(X,t,X,bb,"#007cae",1.5)+line(X-8,t,X+8,t,"#007cae",1.5)+line(X-8,bb,X+8,bb,"#007cae",1.5);}
 return bars+`<circle cx="${f(X)}" cy="${f(Y)}" r="6" fill="none" stroke="#007cae" stroke-width="2"/>`;}).join("");
 if(rows.length!==8||Math.max(maxDx,maxDy,maxCap)>0.01)throw Error(`CSV round trip mismatch: ${maxDx}, ${maxDy}, ${maxCap}`);
 let axes=line(x0,y1,x0,y0)+line(x0,y0,x1,y0);
 for(let i=0;i<=10;i++){let v=.1+i*.01;axes+=line(x(v),y0,x(v),y0+5)+txt(x(v),y0+23,v.toFixed(2),13);}
 for(let i=0;i<=11;i++){let v=i*100;axes+=line(x0-5,y(v),x0,y(v))+txt(x0-9,y(v)+5,String(v),13,"end");}
 axes+=txt((x0+x1)/2,443,"Focus position Y (mm)",18)+txt(20,199,"Induced charge (fC)",18,"middle",'transform="rotate(-90 20 199)"');
 const source=`<use href="#source" xlink:href="#source"/>`;
 const panel=(n,title,body)=>`<g transform="translate(${16+n*(w+16)} 64)">${txt(w/2,-13,title,19)}${body}</g>`;
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${3*w+64}" height="${h+113}" viewBox="0 0 ${3*w+64} ${h+113}" font-family="Arial, sans-serif" fill="#19242c"><rect width="100%" height="100%" fill="white"/><defs><image id="source" width="${w}" height="${h}" href="data:image/png;base64,${source64}" xlink:href="data:image/png;base64,${source64}"/></defs>${txt((3*w+64)/2,23,"Naumann et al. (2014), Figure 7 | source / CSV reconstruction / overlay",22)}${panel(0,label,source)}${panel(1,"Reconstruction from committed CSV",axes+marks)}${panel(2,"CSV values mapped onto source",source+marks)}${txt(16,h+88,"Blue circles and caps: final CSV values; first error bar unresolved. No fitted curve reconstructed.",15,"start")}${txt(16,h+106,"Coordinate round trip checks calibration arithmetic, not independent digitization or scientific acceptance.",14,"start")}</svg>\n`;
 return {svg,check:{rows:rows.length,max_marker_x_residual_px:maxDx,max_marker_y_residual_px:maxDy,max_error_cap_residual_px:maxCap,source_label:label,independent_digitization:false}};
}
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const d=resolve(root,'naumann_et_al_2014');
const source=process.argv[2]||resolve(d,'figures/figure_7_source_bitonal.png');
const label=process.argv[3]||"Source derivative (thresholded, 626 x 460)";
const output=process.argv[4]||resolve(d,'figures/figure_7_comparison.svg');
const result=makeComparison(readFileSync(source).toString('base64'),readFileSync(resolve(d,'digitized/figure_7_charge_vs_focus.csv'),'utf8'),JSON.parse(readFileSync(resolve(d,'figure_7_calibration.json'),'utf8')),label);
writeFileSync(output,result.svg);console.log(JSON.stringify(result.check,null,2));
