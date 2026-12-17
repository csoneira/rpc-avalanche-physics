#!/usr/bin/env node
// Phase 21 original PDF vector extraction. Node.js built-ins only.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase21_manifest.json'),'utf8'));
const buf=fs.readFileSync(path.join(base,m.source_path));
if(crypto.createHash('sha256').update(buf).digest('hex')!==m.source_pdf_sha256)throw Error('Source hash mismatch');
function extract(pdf,inflateBytes,latin,specs){
 const P="lippmann_riegler_2003/",out={},binary={},marks3=[],marks4=[],diagnostics=[],hrows=[],counts={field:0,charge:0},fmt=x=>Number(x.toPrecision(12)).toString(),cv=(v,a)=>a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0]);
 const obj=id=>{let m=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!m)throw Error("missing object "+id);let st=m.index+m[0].length;let end=pdf.indexOf("endobj",st);return pdf.slice(st,end).trimEnd()};
function stream(id){const v=obj(id),h=v.indexOf("stream\n")+7;let l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,h));let len=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(h,h+len),c=>c.charCodeAt(0))))}

 const s=stream(46),h=stream(63);
 const pathAt=(s,off,n,sub)=>{const end=s.indexOf("\nS",off);if(end<off)throw Error("no stroke terminator");const raw=s.slice(off,end);const p=[...raw.matchAll(/^(-?[\d.]+) (-?[\d.]+) ([ml])$/gm)].map(z=>[+z[1],+z[2],z[3],off+z.index]);if(p.length!==n||p.filter(z=>z[2]==="m").length!==sub||p[0][2]!=="m")throw Error("source path mismatch "+off);return {p,other:raw.split("\n").filter(l=>l.trim()&&!/^(-?[\d.]+) (-?[\d.]+) ([ml])$/.test(l.trim()))};};
 for(const sp of specs){
   let rows=[],fieldSummary=null,traceSummary=[];
   for(const [role,off,n,sub] of sp.traces){
     const {p,other}=pathAt(s,off,n,sub);if(other.length)throw Error("unexpected operations at "+off);
     let part=-1,values=[],outside=0,negative=0,previous=null,nonmono=0;
     for(let i=0;i<p.length;i++){
       let [x,y,op,offset]=p[i];if(op==="m"){part++;previous=null;}
       let z=cv(x,sp.x),v=cv(y,role==="field"?sp.field:sp.charge);
       if(z<0||z>.3)outside++;if(v<0)negative++;
       if(previous!==null&&z<previous-1e-10)nonmono++;previous=z;
       rows.push([sp.panel,sp.time_ns,role,off,part,i,op,offset,x,y,fmt(z),fmt(v),role==="field"?"kV/mm":"charges/step"].join(","));
       values.push(v);if(i%12===0||i===p.length-1||op==="m")marks3.push([x,y]);
     }
     counts[role==="field"?"field":"charge"]+=n;
     const min=Math.min(...values),max=Math.max(...values);
     traceSummary.push({role,vertices:n,subpaths:sub,min,max,outside_calibrated_gap:outside,negative_ordinate:negative,backward_segments:nonmono});
     if(role==="field"){fieldSummary={panel:sp.panel,time_ns:sp.time_ns,vertices:n,min,max,peak_z_mm:cv(p[values.indexOf(max)][0],sp.x)};marks3.push(p[values.indexOf(max)].slice(0,2));}
   }
   out[P+`digitized/figure_3${sp.panel}_profiles.csv`]="panel,time_ns,trace_role,form_path_offset,subpath_index,vertex_index,pdf_operator,decoded_stream_offset,form_x_pt,form_y_pt,z_mm,value_as_plotted,unit\n"+rows.join("\n")+"\n";
   diagnostics.push({...fieldSummary,traces:traceSummary});
 }
 const hx=[161.47412,505.10059,0,5e8],hy=[479.44873,612.02734,0,40],hp=pathAt(h,14201,160,1);
 if(hp.other.length)throw Error("unexpected histogram operations");let area=0,moment=0,base=0;
 for(let i=0;i<hp.p.length-1;i++){const [x,y,op,off]=hp.p[i],[xx,yy,next]=hp.p[i+1];if(next==="m"||xx<x-1e-5)throw Error("invalid staircase");if(xx>x+1e-5&&Math.abs(yy-y)<1e-5){const l=cv(x,hx),u=cv(xx,hx),v=cv(y,hy),floor=Math.abs(y-hy[0])<.02;
 hrows.push([hrows.length,off,x,xx,y,fmt(l),fmt(u),fmt(v),floor?"baseline":"nonbaseline"].join(","));marks4.push([(x+xx)/2,y]);if(floor)base++;else{area+=(u-l)*v;moment+=(u-l)*v*(l+u)/2;}}else if(Math.abs(xx-x)>1e-5)throw Error("sloping staircase");}
 if(hrows.length!==80)throw Error("histogram coverage");
 out[P+"digitized/figure_4a_intervals.csv"]="interval_index,decoded_stream_offset,form_x_left_pt,form_x_right_pt,form_y_pt,charge_left_pC,charge_right_pC,counts_as_plotted,level_class\n"+hrows.join("\n")+"\n";
 function makePdf(form,box,marks){const objects={},seen=new Set();function add(id){if(seen.has(id))return;seen.add(id);const v=obj(id);objects[id]=v;const dict=v.split(/\bstream\r?\n/)[0];for(const m of dict.matchAll(/(\d+) 0 R/g))add(+m[1]);}add(form);
const [x0,y0,x1,y1]=box,w=x1-x0,h=y1-y0;let body=`q 1 0 0 1 ${-x0} ${-y0} cm /F Do Q\n`;if(marks.length){body+=`q 1 0 0 1 ${-x0} ${-y0} cm 0.63 0 0.63 RG 0.65 w [] 0 d\n`;for(const [x,y] of marks){let d=2.2;body+=`${(x-d).toFixed(4)} ${y.toFixed(4)} m ${(x+d).toFixed(4)} ${y.toFixed(4)} l ${x.toFixed(4)} ${(y-d).toFixed(4)} m ${x.toFixed(4)} ${(y+d).toFixed(4)} l S\n`;}body+="Q\n";}
objects[1]="<< /Type /Catalog /Pages 2 0 R >>";objects[2]="<< /Type /Pages /Kids [3 0 R] /Count 1 >>";objects[3]=`<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${w} ${h}] /Resources << /XObject << /F ${form} 0 R >> >> /Contents 4 0 R >>`;objects[4]=`<< /Length ${body.length} >>\nstream\n${body}endstream`;
let p="%PDF-1.4\n%\xe2\xe3\xcf\xd3\n",offs={};for(const id of Object.keys(objects).map(Number).sort((a,b)=>a-b)){offs[id]=p.length;p+=`${id} 0 obj\n${objects[id]}\nendobj\n`;}const xref=p.length,n=Math.max(...Object.keys(objects).map(Number))+1;p+=`xref\n0 ${n}\n0000000000 65535 f \n`;for(let id=1;id<n;id++)p+=offs[id]!==undefined?`${String(offs[id]).padStart(10,"0")} 00000 n \n`:"0000000000 00000 f \n";p+=`trailer\n<< /Size ${n} /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF\n`;for(const [id,off] of Object.entries(offs))if(!p.startsWith(id+" 0 obj",off))throw Error("xref");return p;}

 for(const [id,form,box,marks] of [["3",46,[98,125,500,724],marks3],["4a",63,[89,440,518,803],marks4]]){binary[P+`figures/figure_${id}_source_form.pdf`]=makePdf(form,box,[]);binary[P+`validation/figure_${id}_source_overlay.pdf`]=makePdf(form,box,marks);}
 return {out,binary,counts,diagnostics,hist:{form:63,offset:14201,path_vertices:160,intervals:hrows.length,baseline_intervals:base,x:hx,y:hy,printed_mean_pC:8.7e7,visible_width_weighted_mean_pC:moment/area},marks:{figure3:marks3.length,figure4a:marks4.length}};
}
const r=extract(buf.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'),m.figure3.specs);
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of [...Object.entries(r.out),...Object.entries(r.binary)]){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v,p.endsWith('.pdf')?'latin1':'utf8');}
console.log('Regenerated',r.counts,r.hist.intervals,'histogram intervals');
