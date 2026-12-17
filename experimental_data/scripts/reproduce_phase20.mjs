#!/usr/bin/env node
// Regenerate Phase 20 directly from the archived original PDF; Node.js built-ins only.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase20_manifest.json'),'utf8'));
const buf=fs.readFileSync(path.join(base,m.source_path));
if(crypto.createHash('sha256').update(buf).digest('hex')!==m.source_pdf_sha256)throw Error('Source hash mismatch');
function analyse(pdf,inflateBytes,latin){
const P="lippmann_riegler_2003/",out={},binary={},specs=[{panel:"5a",form:79,offsets:[4585,17380,29517,40350],counts:[587,557,497,421],x:[186.03027,510.28711,0,600],y:[524.30469,803.26465,0,8],log:true},{panel:"5b",form:79,offsets:[51626,57702,63940,70339],counts:[279,286,293,293],x:[185.91309,511.06641,0,600],y:[182.63574,454.4668,10,50],log:false}];
const obj=id=>{let m=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!m)throw Error("missing object "+id);let st=m.index+m[0].length;let end=pdf.indexOf("endobj",st);return pdf.slice(st,end).trimEnd()};
function stream(id){const v=obj(id),h=v.indexOf("stream\n")+7;let l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,h));let len=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(h,h+len),c=>c.charCodeAt(0))))}
const s=stream(79),hist=stream(63),cv=(v,a)=>a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0]),fmt=x=>Number(x.toPrecision(12)).toString(),volts=[2.8,3,3.2,3.4],dashes=["[2 2]","[]","[6 2 2 2]","[4 4]"];
const series=[],marks5=[],marks4=[];
for(const spec of specs){let rows=[],raw=[],stats=[];for(let j=0;j<4;j++){let off=spec.offsets[j],part=s.slice(off,s.indexOf("\nS",off)),pts=[...part.matchAll(/^(-?[\d.]+) (-?[\d.]+) ([ml])$/gm)].map(z=>[+z[1],+z[2],z[3],off+z.index]);if(pts.length!==spec.counts[j]||pts[0][2]!=="m"||pts.slice(1).some(z=>z[2]!=="l")||pts.slice(1).some((z,i)=>z[0]<pts[i][0]-1e-8))throw Error("path mismatch "+spec.panel+" "+j);
let peak=null;for(let k=0;k<pts.length;k++){let [x,y,op,offset]=pts[k],t=cv(x,spec.x),v=cv(y,spec.y);if(spec.log)v=10**v;
let rec={t,v,x,y,k};if(!peak||v>peak.v)peak=rec;
raw.push([spec.panel,volts[j],j,k,79,offset,x,y].join(","));
rows.push([spec.panel,volts[j],j,k,x,y,fmt(t),fmt(v)].join(","));
if(k%15===0||k===pts.length-1)marks5.push([x,y]);}
marks5.push([peak.x,peak.y]);stats.push({voltage_kV:volts[j],vertices:pts.length,peak:peak.v,peak_time_au:peak.t,initial:spec.log?10**cv(pts[0][1],spec.y):cv(pts[0][1],spec.y),last_time_au:cv(pts.at(-1)[0],spec.x),last_value:spec.log?10**cv(pts.at(-1)[1],spec.y):cv(pts.at(-1)[1],spec.y)});
}out[P+`digitized/figure_${spec.panel}_full.csv`]="panel,voltage_kV,series_index,vertex_index,form_x_pt,form_y_pt,time_au,"+(spec.log?"electron_population_as_plotted":"maximum_electric_field_kV_mm")+"\n"+rows.join("\n")+"\n";
out[P+`digitized/figure_${spec.panel}_full_raw.csv`]="panel,voltage_kV,series_index,vertex_index,form_object,decoded_stream_offset,form_x_pt,form_y_pt\n"+raw.join("\n")+"\n";series.push({...spec,dashes,stats,vertex_count:rows.length});}
const hpart=hist.slice(1120,hist.indexOf("\nS",1120));let hp=[...hpart.matchAll(/^(-?[\d.]+) (-?[\d.]+) ([ml])$/gm)].map(z=>[+z[1],+z[2],z[3],1120+z.index]);if(hp.length!==418)throw Error("hist path mismatch");
const ticks=hist.slice(10281,11394);const tickPairs=[...ticks.matchAll(/^([\d.]+) ([\d.]+) m\n([\d.]+) ([\d.]+) l$/gm)].map(z=>[+z[1],+z[2],+z[3],+z[4]]);const majors=tickPairs.filter(z=>Math.abs(z[1]-z[3])>8&&Math.abs(z[0]-z[2])<.001).map(z=>z[0]); // labels 0,2,4,6,8,10
if(majors.length<5)throw Error("major ticks");
const hx=[191.16992,508.97363,0,10],hy=[106.61133,417.87012,0,70];let intervals=[];let active=false;for(let i=0;i<hp.length-1;i++){let [x,y,op,offset]=hp[i],[xx,yy,next]=hp[i+1];if(op==="m"&&Math.abs(x-159.37061)<.001&&Math.abs(y-106.61133)<.001)active=true;if(!active)continue;if(next==="m")break;if(xx<x-1e-5)break;if(xx>x+1e-5&&Math.abs(yy-y)<1e-5){let v=cv(y,hy);intervals.push([intervals.length,offset,x,xx,y,fmt(cv(x,hx)),fmt(cv(xx,hx)),fmt(v),Math.abs(y-hy[0])<.02?"baseline":"nonbaseline"].join(","));marks4.push([(x+xx)/2,y]);}}
if(intervals.length<100)throw Error("missing intervals "+intervals.length);
out[P+"digitized/figure_4b_intervals.csv"]="interval_index,decoded_stream_offset,form_x_left_pt,form_x_right_pt,form_y_pt,charge_left_pC,charge_right_pC,counts_as_plotted,level_class\n"+intervals.join("\n")+"\n";
// Build faithful cropped PDFs from the source form and its recursively resolved original dependencies.
// Keep original compressed streams, embedded fonts, color spaces and coordinates.
function makePdf(form,box,marks){const objects={},seen=new Set();function add(id){if(seen.has(id))return;seen.add(id);const v=obj(id);objects[id]=v;const dict=v.split(/\bstream\r?\n/)[0];for(const m of dict.matchAll(/(\d+) 0 R/g))add(+m[1]);}add(form);
const [x0,y0,x1,y1]=box,w=x1-x0,h=y1-y0;let body=`q 1 0 0 1 ${-x0} ${-y0} cm /F Do Q\n`;if(marks.length){body+=`q 1 0 0 1 ${-x0} ${-y0} cm 0.63 0 0.63 RG 0.65 w [] 0 d\n`;for(const [x,y] of marks){let d=2.2;body+=`${(x-d).toFixed(4)} ${y.toFixed(4)} m ${(x+d).toFixed(4)} ${y.toFixed(4)} l ${x.toFixed(4)} ${(y-d).toFixed(4)} m ${x.toFixed(4)} ${(y+d).toFixed(4)} l S\n`;}body+="Q\n";}
objects[1]="<< /Type /Catalog /Pages 2 0 R >>";objects[2]="<< /Type /Pages /Kids [3 0 R] /Count 1 >>";objects[3]=`<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${w} ${h}] /Resources << /XObject << /F ${form} 0 R >> >> /Contents 4 0 R >>`;objects[4]=`<< /Length ${body.length} >>\nstream\n${body}endstream`;
let p="%PDF-1.4\n%\xe2\xe3\xcf\xd3\n",offs={};for(const id of Object.keys(objects).map(Number).sort((a,b)=>a-b)){offs[id]=p.length;p+=`${id} 0 obj\n${objects[id]}\nendobj\n`;}const xref=p.length,n=Math.max(...Object.keys(objects).map(Number))+1;p+=`xref\n0 ${n}\n0000000000 65535 f \n`;for(let id=1;id<n;id++)p+=offs[id]!==undefined?`${String(offs[id]).padStart(10,"0")} 00000 n \n`:"0000000000 00000 f \n";p+=`trailer\n<< /Size ${n} /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF\n`;for(const [id,off] of Object.entries(offs))if(!p.startsWith(id+" 0 obj",off))throw Error("xref");return p;}
for(const [id,form,box,marks] of [["5",79,[104,107,529,831],marks5],["4b",63,[89,68,518,433],marks4]]){binary[P+`figures/figure_${id}_source_form.pdf`]=makePdf(form,box,[]);binary[P+`validation/figure_${id}_source_overlay.pdf`]=makePdf(form,box,marks);}
return {out,binary,series,histogram:{form:63,offset:1120,path_vertices:hp.length,interval_count:intervals.length,x:hx,y:hy,major_ticks:majors,printed_mean_pC:1.95,notes:"Displayed positive-width horizontal runs only, including baseline runs and negative displayed charge coordinate. Counts remain calibrated floating-point graphical levels; no integer rounding, bin reconstruction, or normalization. The first large peak near zero is retained, no pedestal subtraction."},overlay_marks:{figure5:marks5.length,figure4b:marks4.length}};}
const r=analyse(buf.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'));
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of [...Object.entries(r.out),...Object.entries(r.binary)]){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v,p.endsWith('.pdf')?'latin1':'utf8');}
console.log('Regenerated',r.series.map(s=>[s.panel,s.vertex_count]),r.histogram.interval_count,'intervals');
