#!/usr/bin/env node
// Phase 22 original PDF vector marker audit. Node.js built-ins only.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase22_manifest.json'),'utf8'));
const buf=fs.readFileSync(path.join(base,m.source_path));
if(crypto.createHash('sha256').update(buf).digest('hex')!==m.source_pdf_sha256)throw Error('Source hash mismatch');
const old=fs.readFileSync(path.join(base,m.previous_log_csv));
if(crypto.createHash('sha1').update('blob '+old.length+'\0').update(old).digest('hex')!==m.previous_log_git_blob_sha1)throw Error('Previous CSV hash mismatch');
function extract(pdf,inflateBytes,latin,previous,spec){
const P="lippmann_riegler_2003/",out={},binary={},marks=[],fmt=x=>Number(x.toPrecision(12)).toString(),cv=(v,a)=>a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0]);
const obj=id=>{let m=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!m)throw Error("missing object "+id);let st=m.index+m[0].length;let end=pdf.indexOf("endobj",st);return pdf.slice(st,end).trimEnd()};
function stream(id){const v=obj(id),h=v.indexOf("stream\n")+7;let l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,h));let len=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(h,h+len),c=>c.charCodeAt(0))))}

const s=stream(spec.form);
const mpat=/^([\d.]+) ([\d.]+) m\n(?:[\d.]+ [\d.]+ l\n){5}/gm;
function squares(start,end,wRange,hRange){const p=[];for(const m of s.slice(start,end).matchAll(mpat)){const a=[...m[0].matchAll(/([\d.]+) ([\d.]+) [ml]/g)].map(z=>[+z[1],+z[2]]),xs=a.map(z=>z[0]),ys=a.map(z=>z[1]),w=Math.max(...xs)-Math.min(...xs),h=Math.max(...ys)-Math.min(...ys);if(w>=wRange[0]&&w<=wRange[1]&&h>=hRange[0]&&h<=hRange[1])p.push({offset:start+m.index,x:(Math.min(...xs)+Math.max(...xs))/2,y:(Math.min(...ys)+Math.max(...ys))/2,w,h});}return p}
const lo=squares(5786,11000,[4.89,4.92],[4.66,4.69]),li=squares(14992,22000,spec.marker_width_range,spec.marker_height_range);
if(lo.length!==34||li.length!==33)throw Error("square count "+lo.length+" "+li.length);
const prior=previous.trim().split(/\r?\n/).slice(1).map(l=>l.split(","));
if(prior.length!==34)throw Error("prior count");
const rows=[],cross=[],logAudit=[],stats={matched:0,unmatched:0,baseline:0,consistent:0,discrepant:0,max_field_delta:0,max_resolved_relative_delta:0,max_log_prior_rel:0}, xb=spec.linear_form_coordinate_allowance_pt*60/(spec.x[1]-spec.x[0]),yb=spec.linear_form_coordinate_allowance_pt*6/(spec.y[1]-spec.y[0]);
for(const [id,linear,log] of [["total_charge",li.slice(0,16),lo.slice(0,17)],["signal_charge",li.slice(16),lo.slice(17)]]){
const old=prior.filter(z=>z[2]===id);if(old.length!==17||log.length!==17)throw Error("series count");
const lin=linear.map((p,i)=>({...p,i,E:cv(p.x,spec.x),Q:cv(p.y,spec.y)}));
for(const p of lin){rows.push([id,p.i,p.offset,fmt(p.x),fmt(p.y),fmt(p.w),fmt(p.h),fmt(p.E),fmt(p.Q),fmt(xb),fmt(yb),Math.abs(p.Q)<=yb?"baseline_unresolved":"resolved"].join(","));marks.push([p.x,p.y]);}
const used=new Set();
for(let j=0;j<log.length;j++){let p=log[j],E=cv(p.x,spec.log_x),Q=10**cv(p.y,spec.log_y),o=old[j];if(Math.abs(E-+o[7])>.03)throw Error("historical log ordering");const rel=Math.abs(Q/+o[8]-1);stats.max_log_prior_rel=Math.max(stats.max_log_prior_rel,rel);logAudit.push([id,j,p.offset,fmt(p.x),fmt(p.y),fmt(E),fmt(Q),o[7],o[8],fmt(rel)].join(","));
const best=lin.slice().sort((a,b)=>Math.abs(a.E-E)-Math.abs(b.E-E))[0];
if(Math.abs(best.E-E)>spec.field_match_tolerance_kV_cm){if(id!=="total_charge"||j!==0||Q<6)throw Error("unexpected unmatched");cross.push([id,j,fmt(E),fmt(Q),"","","","","","outside_linear_range"].join(","));stats.unmatched++;continue;}
if(used.has(best.i))throw Error("duplicate match");used.add(best.i);stats.matched++;stats.max_field_delta=Math.max(stats.max_field_delta,Math.abs(best.E-E));
const delta=best.Q-Q,relative=delta/Q,logBound=+o[12],status=Math.abs(best.Q)<=yb?"baseline_unresolved":Math.abs(delta)<=yb+logBound?"within_coordinate_allowances":"outside_coordinate_allowances";
if(status==="baseline_unresolved")stats.baseline++;else{stats.max_resolved_relative_delta=Math.max(stats.max_resolved_relative_delta,Math.abs(relative));if(status==="within_coordinate_allowances")stats.consistent++;else stats.discrepant++;}
cross.push([id,j,fmt(E),fmt(Q),best.i,fmt(best.E),fmt(best.Q),fmt(delta),fmt(relative),status].join(","));
}
if(used.size!==lin.length)throw Error("unused linear marker");
}
out[P+"digitized/figure_6b.csv"]="series_id,point_index,decoded_stream_offset,form_x_pt,form_y_pt,marker_width_form_pt,marker_height_form_pt,applied_field_kV_cm,mean_charge_pC_as_plotted,x_coordinate_allowance_kV_cm,y_coordinate_allowance_pC,resolution_class\n"+rows.join("\n")+"\n";
out[P+"validation/figure_6ab_crosscheck.csv"]="series_id,log_point_index,log_field_kV_cm,log_charge_pC,linear_point_index,linear_field_kV_cm,linear_charge_pC,delta_charge_pC,relative_delta,status\n"+cross.join("\n")+"\n";
out[P+"validation/figure_6a_original_form_audit.csv"]="series_id,point_index,decoded_stream_offset,form_x_pt,form_y_pt,form_field_kV_cm,form_charge_pC,previous_field_kV_cm,previous_charge_pC,absolute_relative_charge_difference\n"+logAudit.join("\n")+"\n";
function makePdf(form,box,marks){const objects={},seen=new Set();function add(id){if(seen.has(id))return;seen.add(id);const v=obj(id);objects[id]=v;const dict=v.split(/\bstream\r?\n/)[0];for(const m of dict.matchAll(/(\d+) 0 R/g))add(+m[1]);}add(form);
const [x0,y0,x1,y1]=box,w=x1-x0,h=y1-y0;let body=`q 1 0 0 1 ${-x0} ${-y0} cm /F Do Q\n`;if(marks.length){body+=`q 1 0 0 1 ${-x0} ${-y0} cm 0.63 0 0.63 RG 0.65 w [] 0 d\n`;for(const [x,y] of marks){let d=2.2;body+=`${(x-d).toFixed(4)} ${y.toFixed(4)} m ${(x+d).toFixed(4)} ${y.toFixed(4)} l ${x.toFixed(4)} ${(y-d).toFixed(4)} m ${x.toFixed(4)} ${(y+d).toFixed(4)} l S\n`;}body+="Q\n";}
objects[1]="<< /Type /Catalog /Pages 2 0 R >>";objects[2]="<< /Type /Pages /Kids [3 0 R] /Count 1 >>";objects[3]=`<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${w} ${h}] /Resources << /XObject << /F ${form} 0 R >> >> /Contents 4 0 R >>`;objects[4]=`<< /Length ${body.length} >>\nstream\n${body}endstream`;
let p="%PDF-1.4\n%\xe2\xe3\xcf\xd3\n",offs={};for(const id of Object.keys(objects).map(Number).sort((a,b)=>a-b)){offs[id]=p.length;p+=`${id} 0 obj\n${objects[id]}\nendobj\n`;}const xref=p.length,n=Math.max(...Object.keys(objects).map(Number))+1;p+=`xref\n0 ${n}\n0000000000 65535 f \n`;for(let id=1;id<n;id++)p+=offs[id]!==undefined?`${String(offs[id]).padStart(10,"0")} 00000 n \n`:"0000000000 00000 f \n";p+=`trailer\n<< /Size ${n} /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF\n`;for(const [id,off] of Object.entries(offs))if(!p.startsWith(id+" 0 obj",off))throw Error("xref");return p;}

const box=[95,69,520,425];binary[P+"figures/figure_6b_source_form.pdf"]=makePdf(spec.form,box,[]);binary[P+"validation/figure_6b_source_overlay.pdf"]=makePdf(spec.form,box,marks);
// Numerical comparison plot: original log markers mapped into linear coordinates. The PDF overlay is separate source evidence.
const W=900,H=500,L=78,R=25,T=52,B=65,pw=W-L-R,ph=H-T-B;
const X=e=>L+(e-60)/60*pw,Y=q=>T+ph-(q/6)*ph;
const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;");
let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><rect width="100%" height="100%" fill="white"/><g font-family="Arial,sans-serif" fill="#172334" font-size="13"><text x="${L}" y="25" font-size="19" font-weight="bold">Figure 6(a,b): cross-scale marker audit</text><text x="${L}" y="43" font-size="12">Same simulation, independent graphical representations; not independent physical observations</text>`;
for(let e=60;e<=120;e+=10){svg+=`<path d="M${X(e)} ${T}V${Y(0)}" stroke="#e5e9ef"/><text x="${X(e)}" y="${Y(0)+22}" text-anchor="middle">${e}</text>`}
for(let j=0;j<=6;j++){svg+=`<path d="M${L} ${Y(j)}H${W-R}" stroke="#e5e9ef"/><text x="${L-12}" y="${Y(j)+4}" text-anchor="end">${j}</text>`}
svg+=`<path d="M${L} ${T}V${Y(0)}H${W-R}" fill="none" stroke="#172334"/><text x="${L+pw/2}" y="${H-10}" text-anchor="middle">Applied electric field (kV/cm)</text><text transform="translate(22 ${T+ph/2}) rotate(-90)" text-anchor="middle">Mean charge (pC)</text><defs><clipPath id="clip"><rect x="${L}" y="${T}" width="${pw}" height="${ph}"/></clipPath></defs><g clip-path="url(#clip)">`;
for(const line of cross){const z=line.split(","),col=z[0]==="total_charge"?"#245992":"#ab572d",e=+z[2],q=+z[3];if(q<=6)svg+=`<circle cx="${X(e)}" cy="${Y(q)}" r="5" fill="none" stroke="${col}" stroke-width="1.7"/>`;if(z[4]!==""){const e2=+z[5],q2=+z[6];svg+=`<path d="M${X(e2)-3} ${Y(q2)-3}h6v6h-6Z" fill="${col}" opacity=".72"/>`;}}
svg+=`</g><rect x="${L+13}" y="${T+10}" width="310" height="72" rx="4" fill="white" stroke="#d3dae2"/><text x="${L+23}" y="${T+28}" fill="#245992">Blue: total charge</text><text x="${L+165}" y="${T+28}" fill="#ab572d">Orange: signal charge</text><circle cx="${L+28}" cy="${T+46}" r="5" fill="none" stroke="#172334"/><text x="${L+40}" y="${T+50}">Log panel</text><rect x="${L+140}" y="${T+42}" width="7" height="7" fill="#172334"/><text x="${L+154}" y="${T+50}">Linear panel</text><text x="${L+23}" y="${T+68}" font-size="11">Highest total marker (7.706 pC) lies outside panel.</text></g></svg>\n`;
out[P+"validation/figure_6ab_crosscheck.svg"]=svg;
return {out,binary,stats,xb,yb,marks:marks.length};
}
const r=extract(buf.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'),old.toString('utf8'),m.figure6);
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of [...Object.entries(r.out),...Object.entries(r.binary)]){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v,p.endsWith('.pdf')?'latin1':'utf8');}
console.log(JSON.stringify(r.stats,null,2));
