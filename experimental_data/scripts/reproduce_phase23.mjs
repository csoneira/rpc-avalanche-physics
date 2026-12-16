#!/usr/bin/env node
// Phase 23: extract original Fig.18 trajectories and regenerate printed-table transcriptions.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase23_manifest.json'),'utf8'));
const gitBlob=b=>crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex');
const buf=fs.readFileSync(path.join(base,'..',m.figure18.source_path));
if(gitBlob(buf)!==m.figure18.source_git_blob_sha1)throw Error('Source Git blob mismatch');
const old={};for(const s of m.figure18.specs){const b=fs.readFileSync(path.join(base,s.previous_raw_csv));if(gitBlob(b)!==m.figure18.previous_raw_csv_git_sha1[s.previous_raw_csv])throw Error('Previous CSV mismatch');old[s.panel]=b.toString('utf8');}
function extract(pdf,inflateBytes,latin,previous,specs,transcription){
const P="lippmann_riegler_2004/",L="lippmann_2003_thesis/",N="timing_rpc_gas_2014/",out={},summary=[],fmt=x=>Number(x.toPrecision(12)).toString(),cv=(v,a)=>a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0]);
const obj=id=>{let a=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!a)throw Error("missing object "+id);let st=a.index+a[0].length;return pdf.slice(st,pdf.indexOf("endobj",st)).trimEnd()};
function stream(id){const v=obj(id),m=/\bstream\r?\n/.exec(v);const h=m.index+m[0].length;let l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,h));let len=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(h,h+len),c=>c.charCodeAt(0))))}
if(!/\/Contents 113 0 R/.test(obj(110)))throw Error("source page object mismatch");
const s=stream(113);let total=0,oldTotal=0,maxRawDelta=0;
for(const sp of specs){
 let rows=[],ss=[];
 const old=previous[sp.panel].trim().split(/\r?\n/).slice(1).map(l=>l.split(","));
 if(old.length!==sp.previous_count)throw Error("previous count");
 oldTotal+=old.length;
 const tb=.5*Math.abs((sp.axis_x[3]-sp.axis_x[2])/(sp.axis_x[1]-sp.axis_x[0])),dy=.5*Math.abs((sp.axis_y[3]-sp.axis_y[2])/(sp.axis_y[1]-sp.axis_y[0]));
 for(let j=0;j<2;j++){
   const off=sp.stream_offsets[j],end=s.indexOf("\nS",off),raw=s.slice(off,end);
   const p=[...raw.matchAll(/^(-?[\d.]+) (-?[\d.]+) ([ml])$/gm)].map(z=>[+z[1],+z[2],z[3],off+z.index]);
   if(p.length!==sp.vertex_counts[j]||p[0][2]!=="m"||p.slice(1).some(z=>z[2]!=="l")||raw.split("\n").some(l=>l.trim()&&!/^(-?[\d.]+) (-?[\d.]+) ([ml])$/.test(l.trim())))throw Error("path mismatch "+sp.panel+" "+j);
   const id=j===0?"1.5D":"2D",values=[],times=[];
   for(let i=0;i<p.length;i++){
     let [x,y,op,offset]=p[i],yt=742-y,t=cv(x,sp.axis_x),v0=cv(yt,sp.axis_y),v=sp.log_y?10**v0:v0,yb=sp.log_y?v*(10**dy-1):dy;
     if(i&&t<times.at(-1)-1e-8)throw Error("nonmonotonic time");
     values.push(v);times.push(t);
     rows.push([id,sp.path_indices[j],i,113,offset,x,y,fmt(yt),fmt(t),fmt(v),fmt(tb),fmt(yb),sp.log_y&&Math.abs(yt-sp.axis_y[0])<.01?1:0].join(","));
   }
   for(const z of old.filter(z=>z[0]===id)){const k=+z[2];if(k>=p.length||+z[1]!==sp.path_indices[j])throw Error("sample index");const d=Math.max(Math.abs(p[k][0]-+z[3]),Math.abs(742-p[k][1]-+z[4]));maxRawDelta=Math.max(maxRawDelta,d);if(d>.002)throw Error("raw coordinate correspondence "+sp.panel+" "+id+" "+d);}
   const mx=Math.max(...values);
   ss.push({series_id:id,vertices:p.length,max_as_plotted:mx,time_of_max_ns:times[values.indexOf(mx)],end_as_plotted:values.at(-1),end_time_ns:times.at(-1)});
 }
 total+=rows.length;
 out[P+"digitized/figure_"+sp.panel+"_full.csv"]="series_id,previous_pdf_path_index,vertex_index,source_content_object,decoded_stream_offset,pdf_x_bottom_origin_pt,pdf_y_bottom_origin_pt,pdf_y_top_origin_pt,time_ns,"+sp.quantity+",time_digitization_bound_ns,y_digitization_bound,at_log_floor\n"+rows.join("\n")+"\n";
 summary.push({panel:sp.panel,quantity:sp.quantity,rows:rows.length,series:ss});
}
const csv=o=>o.columns.join(",")+"\n"+o.rows.map(v=>v.join(",")).join("\n")+"\n";
for(const k of ["table_4_1","table_4_2","table_4_3"])out[L+"digitized/"+k+".csv"]=csv(transcription[k]);
out[N+"digitized/sections_3_1_3_2_printed_measurements.csv"]=csv(transcription.naumann_measurements);
out[N+"digitized/section_3_2_cited_simulation_reference.csv"]=csv(transcription.naumann_reference);
return {out,summary,total,oldTotal,maxRawDelta};
}
const r=extract(buf.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'),old,m.figure18.specs,m.transcription);
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of Object.entries(r.out)){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v);}
console.log('Regenerated',r.total,'vertices and printed tables');
