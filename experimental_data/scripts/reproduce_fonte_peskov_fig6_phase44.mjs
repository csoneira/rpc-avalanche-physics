import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
function decode(s){const alphabet="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";let bits=0,v=0,out=[];for(const c of s){if(c==="=")break;const n=alphabet.indexOf(c);if(n<0)continue;v=(v<<6)|n;bits+=6;if(bits>=8){bits-=8;out.push((v>>>bits)&255)}}return out}
function gen(key,payload,cfg,source){
const p=cfg.panels[key],bytes=decode(payload),rows=[];if(bytes.length!==p.unique*4)throw Error(key+" length");
for(let i=0;i<bytes.length;i+=4){const v=(bytes[i]<<24|bytes[i+1]<<16|bytes[i+2]<<8|bytes[i+3])>>>0;const gx=p.min_grid[0]+(v>>>20),gy=p.min_grid[1]+((v>>>10)&1023),n=v&1023;const x=gx*.12,y=gy*.12+.08;const q=(x-p.x[0])/(p.x[1]-p.x[0]),f=(y-p.y[0])/(p.y[1]-p.y[0]);rows.push([key,gx,gy,x.toFixed(2),y.toFixed(2),q.toFixed(9),f.toFixed(9),n]);}
if(rows.reduce((s,r)=>s+r[7],0)!==p.paths||new Set(rows.map(r=>r[1]+","+r[2])).size!==p.unique||rows.some(r=>r[7]<1))throw Error(key+" count");
const csv="panel,x_grid_index,y_grid_index,x_pt,y_pt,total_signal_charge_pC,fast_signal_charge_arb_units,vector_marker_multiplicity\n"+rows.map(r=>r.join(",")).join("\n")+"\n";
const points=csv.trim().split("\n").slice(1).map(l=>l.split(","));
const [cx,cy,rx,ry]=p.crop,W=rx-cx,H=ry-cy,X=q=>p.x[0]+q*(p.x[1]-p.x[0])-cx,Y=q=>p.y[0]+q*(p.y[1]-p.y[0])-cy;
const f=v=>v.toFixed(4),text=(x,y,s,size=5,anchor="middle")=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}">${s}</text>`,line=(x,y,x2,y2)=>`<path d="M${f(x)} ${f(y)}L${f(x2)} ${f(y2)}" fill="none" stroke="#333" stroke-width=".3"/>`;
const marks=points.map(r=>`<circle cx="${f(X(+r[5]))}" cy="${f(Y(+r[6]))}" r=".36" fill="#0076ac"/>`).join("");
const residual=Math.max(...points.flatMap(r=>[Math.abs(X(+r[5])+cx- +r[3]),Math.abs(Y(+r[6])+cy- +r[4])]));
const xres=Math.max(...p.x_ticks.map((v,i)=>Math.abs(v-cx-X(i/2)))),yres=Math.max(...p.y_ticks.map((v,i)=>Math.abs(v-cy-Y(i/5))));
let axes=line(X(-.06),Y(-.06),X(1),Y(-.06))+line(X(-.06),Y(-.06),X(-.06),Y(1.2));
for(const q of [0,.5,1])axes+=line(X(q),Y(-.06),X(q),Y(-.03))+text(X(q),Y(-.06)+5,String(q),5);
for(const q of [0,.2,.4,.6,.8,1])axes+=line(X(-.06),Y(q),X(-.04),Y(q))+text(X(-.06)-2,Y(q)+1.4,String(q),5,"end");
const img=`<use href="#source" xlink:href="#source"/>`,panel=(i,title,body)=>`<g transform="translate(${5+i*(W+5)} 24)">${text(W/2,-5,title,6)}${body}</g>`;
const w=3*W+20,h=H+49;
const svg=`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w*3}" height="${h*3}" viewBox="0 0 ${w} ${h}" font-family="Arial,sans-serif" fill="#222"><rect width="100%" height="100%" fill="white"/><defs><image id="source" width="${W}" height="${H}" xlink:href="data:image/png;base64,${source}"/></defs>${text(w/2,8,`Fonte &amp; Peskov Figure 6: ${p.gas}, 0.1 mm`,7)}${panel(0,"Original PDF crop",img)}${panel(1,"Reconstruction from final CSV",axes+marks)}${panel(2,"CSV over original",img+marks)}${text(w/2,H+34,"Total signal charge (pC); fast signal charge (arbitrary units).",5.5)}${text(w/2,H+42,`${p.unique} unique positions / ${p.paths} vector paths; multiplicities in CSV; no inferred event count.`,5.5)}</svg>\n`;
return {csv,svg,checks:{unique_positions:rows.length,marker_paths:p.paths,maximum_multiplicity:Math.max(...rows.map(r=>r[7])),roundtrip_pt:residual,x_tick_residual_pt:xres,y_tick_residual_pt:yres,negative_calibrated_total_positions:rows.filter(r=>+r[5]<0).length,independent_review:false}}}
const d=resolve(dirname(fileURLToPath(import.meta.url)),'../fonte_peskov_2002');const read=p=>readFileSync(resolve(d,p),'utf8');const cfg=JSON.parse(read('figure_6_phase44_calibration.json')),packed=JSON.parse(read('raw/figure_6_phase44_packed_geometry.json')).packed;const checks={};for(const k of Object.keys(packed)){const g=gen(k,packed[k],cfg,readFileSync(resolve(d,'figures/figure_6_'+k+'_source.png')).toString('base64'));writeFileSync(resolve(d,'digitized/figure_6_'+k+'.csv'),g.csv);writeFileSync(resolve(d,'figures/figure_6_'+k+'_comparison.svg'),g.svg);checks[k]=g.checks;}writeFileSync(resolve(d,'figure_6_phase44_checks.json'),JSON.stringify(checks,null,2)+'\n');
