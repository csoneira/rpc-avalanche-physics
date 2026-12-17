#!/usr/bin/env node
// Phase 25 source-vector marker extraction; Node built-ins only.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase25_manifest.json'),'utf8'));
const b=fs.readFileSync(path.join(base,'..',m.source_path));
if(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==m.source_git_blob_sha1)throw Error('Source Git blob mismatch');
function extract(pdf,inflateBytes,latin,specs){
 const P="lippmann_riegler_2004/",out={},summary=[],fmt=x=>Number(x.toPrecision(10)).toString(),cv=(v,a)=>a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0]);
 const obj=id=>{let a=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!a)throw Error("missing object "+id);let st=a.index+a[0].length;return pdf.slice(st,pdf.indexOf("endobj",st)).trimEnd()};
 function stream(id){const v=obj(id),m=/\bstream\r?\n/.exec(v);const h=m.index+m[0].length;let l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,h));let len=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(h,h+len),c=>c.charCodeAt(0))))}
 let total=0;
 for(const sp of specs){
   if(!obj(sp.page_object).includes("/Contents "+sp.content+" 0 R"))throw Error("source identity");
   const s=stream(sp.content),rows=[],stats=[];
   for(const g of sp.series){
     const [a,b]=g.range,seg=s.slice(a,b),re=/(-?[\d.]+)\s+(-?[\d.]+)\s+m\s+(?:(?:-?[\d.]+\s+){6}c\s*){4}(B\*|f\*)/g;
     const markers=[...seg.matchAll(re)];
     if(markers.length!==g.expected)throw Error("marker count "+sp.figure+" "+g.id+" "+markers.length);
     let ops={},xy=new Set(),xs=[],ys=[],rawMin=Infinity,rawMax=-Infinity;
     const dx=.5*Math.abs((sp.x[3]-sp.x[2])/(sp.x[1]-sp.x[0])),dy=.5*Math.abs((sp.y[3]-sp.y[2])/(sp.y[1]-sp.y[0]));
     for(let i=0;i<markers.length;i++){
       const m=markers[i],n=m[0].match(/-?[\d.]+/g).map(Number),xx=n.filter((_,k)=>k%2===0),yy=n.filter((_,k)=>k%2===1);
       const x0=Math.min(...xx),x1=Math.max(...xx),y0=Math.min(...yy),y1=Math.max(...yy),x=(x0+x1)/2,y=Math.abs((y0+y1)/2),w=x1-x0,h=y1-y0;
       if(w<g.marker_width[0]||w>g.marker_width[1]||h<.4||h>.75)throw Error("marker geometry "+sp.figure+" "+i+" "+w+" "+h);
       const X=cv(x,sp.x),Y=cv(y,sp.y);ops[m[3]]=(ops[m[3]]||0)+1;xy.add(fmt(x)+","+fmt(y));xs.push(X);ys.push(Y);rawMin=Math.min(rawMin,w);rawMax=Math.max(rawMax,w);
       rows.push([g.id,i,a+m.index,m[3],fmt(x),fmt(y),fmt(w),fmt(h),fmt(X),fmt(Y),fmt(dx),fmt(dy)].join(","));
     }
     if(JSON.stringify(ops)!==JSON.stringify(g.operator_counts))throw Error("operator count");
     stats.push({series_id:g.id,markers:markers.length,unique_coordinate_pairs:xy.size,repeated_coordinate_rows:markers.length-xy.size,operator_counts:ops,marker_width_range_pt:[rawMin,rawMax],x_range:[Math.min(...xs),Math.max(...xs)],y_range:[Math.min(...ys),Math.max(...ys)]});
   }
   total+=rows.length;out[P+`digitized/figure_${sp.figure}_scatter.csv`]="series_id,marker_index,decoded_stream_offset,paint_operator,source_x_top_pt,source_y_top_pt,marker_width_pt,marker_height_pt,"+sp.x_column+","+sp.y_column+",x_coordinate_allowance,y_coordinate_allowance\n"+rows.join("\n")+"\n";
   summary.push({figure:sp.figure,rows:rows.length,series:stats});
 }
 return {out,summary,total};
}
const r=extract(b.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'),m.specs);
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of Object.entries(r.out)){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v);}
console.log('Regenerated',r.total,'marker centres');
