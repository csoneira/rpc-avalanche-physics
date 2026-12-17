#!/usr/bin/env node
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase28_manifest.json'),'utf8'));
const b=fs.readFileSync(path.join(base,'..',m.source_path));
if(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==m.source_git_blob_sha1)throw Error('Source Git blob mismatch');
function extract(pdf,inflateBytes,latin,specs){
 const obj=id=>{let a=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!a)throw Error("object "+id);let st=a.index+a[0].length;return pdf.slice(st,pdf.indexOf("endobj",st)).trimEnd()};
 function stream(id){const v=obj(id),m=/\bstream\r?\n/.exec(v),st=m.index+m[0].length,l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,st)),n=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(st,st+n),c=>c.charCodeAt(0))))}
 if(!obj(97).includes("/Contents 99 0 R"))throw Error("page identity");
 const s=stream(99);if(s.length!==50841)throw Error("stream length");
 const P="lippmann_riegler_2004/",out={},summary=[],fmt=x=>Number(x.toPrecision(10)).toString(),pops=[];
 for(const a of specs){
  const [xl,xr,yt,yb]=a.bounds, z=x=>.3*(x-xl)/(xr-xl),rad=y=>.1-.2*(y-yt)/(yb-yt),edges=[],adj=new Map(),pointKey=p=>p[0]+","+p[1];
  if(!s.includes("t="+a.time_ns+"ns; "+a.electrons+" electrons"))throw Error("label");
  for(let k=0;k<a.groups.length;k++){let [off,n]=a.groups[k],prefix="q 1 0 0 -1 0 0 cm\n";if(!s.startsWith(prefix,off))throw Error("group");let start=off+prefix.length,end=s.indexOf(" S Q",start),raw=s.slice(start,end);
   if(raw.replace(/-?[\d.]+\s+-?[\d.]+\s+[ml]\b/g,"").trim())throw Error("operation");
   let p=[...raw.matchAll(/(-?[\d.]+)\s+(-?[\d.]+)\s+([ml])\b/g)].map(m=>[+m[1],-m[2],m[3],start+m.index]);
   if(p.length!==2*n)throw Error("count");
   for(let j=0;j<p.length;j+=2){let u=p[j],v=p[j+1];if(u[2]!=="m"||v[2]!=="l")throw Error("not independent segment");for(let q of [u,v])if(q[0]<xl||q[0]>xr||q[1]<yt||q[1]>yb)throw Error("outside");
    let e=edges.length;edges.push({u,v,k,e});for(let [x,y] of [[u,v],[v,u]]){let xk=pointKey(x),yk=pointKey(y);if(!adj.has(xk))adj.set(xk,[]);adj.get(xk).push([yk,e]);}
   }
  }
  let visited=new Set(),components=[],compOf=new Map();
  for(let q of adj.keys()){if(visited.has(q))continue;let stack=[q],verts=[],es=new Set();visited.add(q);while(stack.length){let k=stack.pop();verts.push(k);for(let [next,e] of adj.get(k)){es.add(e);if(!visited.has(next)){visited.add(next);stack.push(next)}}}
   const id=components.length,degree={};for(let k of verts){let d=adj.get(k).length;degree[d]=(degree[d]||0)+1}for(let e of es)compOf.set(e,id);
   components.push({id,vertices:verts.length,segments:es.size,degree_histogram:degree,closed_simple:verts.every(k=>adj.get(k).length===2)&&verts.length>=3});
  }
  let rows=["panel,time_ns,segment_index,source_group_index,decoded_stream_offset_m,decoded_stream_offset_l,component_id_exact_pdf_endpoint,source_x1_top_pt,source_y1_top_pt,source_x2_top_pt,source_y2_top_pt,z1_mm,r1_signed_mm,z2_mm,r2_signed_mm,density_level"];
  for(let {u,v,k,e} of edges)rows.push([a.panel,a.time_ns,e,k,u[3],v[3],compOf.get(e),u[0],u[1],v[0],v[1],fmt(z(u[0])),fmt(rad(u[1])),fmt(z(v[0])),fmt(rad(v[1])),""].join(","));
  out[P+"digitized/figure_20"+a.panel+"_contour_segments.csv"]=rows.join("\n")+"\n";
  const vv=edges.flatMap(e=>[e.u,e.v]),zs=vv.map(v=>z(v[0])),rs=vv.map(v=>rad(v[1]));
  let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="640" height="460" viewBox="0 0 640 460"><rect width="640" height="460" fill="white"/><text x="320" y="24" text-anchor="middle" font-family="sans-serif" font-size="16">Fig. 20${a.panel} | t=${a.time_ns} ns | N=${a.electrons}</text><g transform="translate(80 45) scale(${480/(xr-xl)} ${360/(yb-yt)}) translate(${-xl} ${-yt})" fill="none" stroke="#154c78" stroke-width="0.5">`+edges.map(({u,v})=>`<path d="M${u[0]} ${u[1]}L${v[0]} ${v[1]}"/>`).join("")+`</g><rect x="80" y="45" width="480" height="360" fill="none" stroke="black"/><g font-family="sans-serif" font-size="12" text-anchor="middle"><text x="80" y="421">0</text><text x="240" y="421">0.1</text><text x="400" y="421">0.2</text><text x="560" y="421">0.3</text><text x="320" y="443">z [mm]</text><text x="63" y="49">0.1</text><text x="63" y="229">0</text><text x="63" y="409">-0.1</text><text transform="translate(20 225) rotate(-90)">signed r [mm]</text></g></svg>\n`;
  out[P+"validation/figure_20"+a.panel+"_contour_reconstruction.svg"]=svg;
  summary.push({panel:a.panel,segments:edges.length,unique_exact_vertices:adj.size,components,closed_components:components.filter(c=>c.closed_simple).length,z_extent_mm:[Math.min(...zs),Math.max(...zs)],r_extent_mm:[Math.min(...rs),Math.max(...rs)],coordinate_allowance_mm:[.5*.3/(xr-xl),.5*.2/(yb-yt)]});
  pops.push([a.panel,a.time_ns,a.electrons,.3,2.8].join(","));
 }
 out[P+"digitized/figure_20_snapshot_populations.csv"]="panel,time_ns,electrons,gap_mm,voltage_kV\n"+pops.join("\n")+"\n";
 return {out,summary,total:summary.reduce((a,b)=>a+b.segments,0)};
}
const r=extract(b.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'),m.specs);
if(r.total!==m.counts.new_contour_segment_rows)throw Error('row count');
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of Object.entries(r.out)){let target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v);}
console.log('Regenerated',r.total,'contour segments and two population labels');
