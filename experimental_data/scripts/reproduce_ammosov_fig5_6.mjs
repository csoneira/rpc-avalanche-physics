import {readFileSync,writeFileSync} from 'node:fs';
import {resolve,dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
function generate(raw,cal,n,source){
 const cfg=cal.figures[n],parse=s=>s.trim().split(/\r?\n/).slice(1).map(l=>l.split(",")),rr=parse(raw).filter(r=>+r[0]===n);
 const convert=(p,axis,reverse=false)=>{const [[p0,v0],[p1,v1]]=axis.anchors;const l=axis.scale==="log10",a=l?Math.log10(v0):v0,b=l?Math.log10(v1):v1;if(reverse)return p0+((l?Math.log10(p):p)-a)*(p1-p0)/(b-a);const z=a+(p-p0)*(b-a)/(p1-p0);return l?10**z:z};
 const f=v=>Number(v).toFixed(8);const rows=rr.map(([fig,id,series,l,t,r,b,top,bot])=>{
 let x=(+l+ +r)/2,y=(+t+ +b)/2,v=convert(x,cal.x),q=convert(y,cfg.y),snap=n===6&&Math.abs(y-cfg.y.anchors[1][0])<cal.boundary_snap_pt;
 let z=snap?1:q;if(n===6&&(z<0||z>1))throw Error("probability range");return [cfg.dataset,id,series,f(x),f(y),f(v),f(q),f(z),snap?1:0,top===""?"":f(convert(+top,cfg.y)),bot===""?"":f(convert(+bot,cfg.y)),cal.coordinate_allowance_pt];
 });
 if(rows.length!==(n===5?13:9))throw Error("count");
 const csv=["dataset_id,path_index,series,x_pt,y_pt,voltage_kV,value_raw,value,boundary_snapped,visible_upper_endpoint_value,visible_lower_endpoint_value,coordinate_allowance_pt",...rows.map(r=>r.join(","))].join("\n")+"\n";
 const points=csv.trim().split("\n").slice(1).map(l=>l.split(","));
 const [cx,cy]=cfg.crop, X=v=>convert(v,cal.x,true)-cx,Y=v=>convert(v,cfg.y,true)-cy;
 const ff=v=>Number(v).toFixed(4),text=(x,y,s,size=12,anchor="middle",extra="")=>`<text x="${x}" y="${y}" font-size="${size}" text-anchor="${anchor}" ${extra}>${s}</text>`,line=(x1,y1,x2,y2,stroke="#333",w=.8)=>`<line x1="${ff(x1)}" y1="${ff(y1)}" x2="${ff(x2)}" y2="${ff(y2)}" stroke="${stroke}" stroke-width="${w}"/>`;
 const colors={avalanche:"#0079a8",streamer_A:"#b44226",streamer_B:"#36804a"};
 const marks=points.map(r=>{let x=X(+r[5]),y=Y(+r[7]),c=colors[r[2]],s=r[2]==="avalanche"?`<circle cx="${ff(x)}" cy="${ff(y)}" r="5" fill="none" stroke="${c}" stroke-width="1.4"/>`:r[2]==="streamer_B"?`<rect x="${ff(x-5)}" y="${ff(y-5)}" width="10" height="10" fill="none" stroke="${c}" stroke-width="1.4"/>`:`<path d="M${ff(x)} ${ff(y-6)} L${ff(x-5.5)} ${ff(y+5)} L${ff(x+5.5)} ${ff(y+5)} Z" fill="none" stroke="${c}" stroke-width="1.4"/>`;for(const k of [9,10])if(r[k]!==""){let e=Y(+r[k]);s+=line(x,y,x,e,c,1)+line(x-4,e,x+4,e,c,1)}return s}).join("");
 const l=X(7.2),r=X(8.8),b=Y(n===5?.1:0),t=n===5?186.4448-cy:498.2048-cy;
 let axes=`<rect x="${ff(l)}" y="${ff(t)}" width="${ff(r-l)}" height="${ff(b-t)}" fill="none" stroke="#333" stroke-width=".8"/>`;for(let i=0;i<9;i++){let v=7.2+.2*i;axes+=line(X(v),b,X(v),b-5)+text(X(v),b+13,v.toFixed(1),10)}for(const v of n===5?[.1,1,10,100]:[0,.2,.4,.6,.8,1])axes+=line(l,Y(v),l+5,Y(v))+text(l-8,Y(v)+3,String(v),10,"end");
 axes+=text((l+r)/2,191,"HV (kV)",11)+text(12,(t+b)/2,n===5?"Mean induced charge (pC)":"Streamer probability",11,"middle",`transform="rotate(-90 12 ${(t+b)/2})"`);
 const panel=(i,title,body)=>`<g transform="translate(${12+i*392} 58)">${text(188,-12,title,15)}${body}</g>`,im=`<use href="#source" xlink:href="#source"/>`;
 const svg=`<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1184" height="325" viewBox="0 0 1184 325" font-family="Arial,sans-serif" fill="#222"><rect width="100%" height="100%" fill="white"/><defs><image id="source" width="376" height="197" xlink:href="data:image/png;base64,${source}"/></defs>${text(592,22,`Ammosov et al. (2002), Figure ${n} | maximum UV intensity`,20)}${panel(0,"Original PDF crop",im)}${panel(1,"Reconstruction from final CSV",axes+marks)}${panel(2,"CSV values superimposed",im+marks)}${text(12,276,"Circle: avalanche; square: streamer B; triangle: streamer A. Visible error endpoints retained; guide curves excluded.",13,"start")}${text(12,296,"Source: arXiv:hep-ex/0204026v1, printed p.12. Unthresholded grayscale rendering, 72 dpi.",12,"start")}${text(12,314,"Error endpoint statistical meaning not established. Provisional extraction; not independent scientific validation.",12,"start")}</svg>\n`;
 const residual=Math.max(...points.flatMap(r=>[Math.abs(X(+r[5])+cx- +r[3]),Math.abs(Y(+r[7])+cy- +r[4])]));
 const ticks=axis=>Math.max(...axis.intermediate_ticks.map(([p,v])=>Math.abs(p-convert(v,axis,true))));
 if(residual>.01||ticks(cal.x)>.3||ticks(cfg.y)>.3)throw Error("calibration check");
 return {csv,svg,checks:{markers:points.length,series_counts:Object.fromEntries([...new Set(points.map(r=>r[2]))].map(s=>[s,points.filter(r=>r[2]===s).length])),visible_upper_endpoints:points.filter(r=>r[9]!=="").length,visible_lower_endpoints:points.filter(r=>r[10]!=="").length,roundtrip_residual_pt:residual,x_tick_residual_pt:ticks(cal.x),y_tick_residual_pt:ticks(cfg.y),independent_review:false}};
}
const d=resolve(dirname(fileURLToPath(import.meta.url)),'../ammosov_et_al_2002');const read=p=>readFileSync(resolve(d,p),'utf8');const cal=JSON.parse(read('figures_5_6_calibration.json'));for(const n of [5,6]){const g=generate(read('raw/figures_5_6_marker_bounds.csv'),cal,n,readFileSync(resolve(d,'figures/figure_'+n+'_source.png')).toString('base64'));writeFileSync(resolve(d,'digitized/figure_'+n+'_data.csv'),g.csv);writeFileSync(resolve(d,'figures/figure_'+n+'_comparison.svg'),g.svg);writeFileSync(resolve(d,'figure_'+n+'_checks.json'),JSON.stringify(g.checks,null,2)+'\n');}
