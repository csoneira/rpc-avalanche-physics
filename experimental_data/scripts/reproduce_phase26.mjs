#!/usr/bin/env node
// Phase 26: vector extraction, Node built-ins only.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase26_manifest.json'),'utf8'));
const b=fs.readFileSync(path.join(base,'..',m.source_path));
if(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==m.source_git_blob_sha1)throw Error('Source Git blob mismatch');
function extract(pdf,inflateBytes,latin,specs){
 const P="lippmann_riegler_2004/",out={},summary={},fmt=x=>Number(x.toPrecision(11)).toString(),cv=(v,a)=>a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0]);
 const obj=id=>{let a=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!a)throw Error("missing object "+id);let st=a.index+a[0].length;return pdf.slice(st,pdf.indexOf("endobj",st)).trimEnd()};
 function stream(id){const v=obj(id),m=/\bstream\r?\n/.exec(v);const h=m.index+m[0].length;let l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,h));let len=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(h,h+len),c=>c.charCodeAt(0))))}
 function get(sp){if(!obj(sp.page_object).includes("/Contents "+sp.content+" 0 R"))throw Error("page");return stream(sp.content)}
 const c=specs.convergence,s=get(c),rows=[],stats=[];
 for(const a of c.series){let off=s.indexOf(a.first),end=s.indexOf(" S Q",off);if(off<0||end<0)throw Error("convergence path");let p=[...s.slice(off,end).matchAll(/([\d.]+)\s+(-[\d.]+)\s+([ml])/g)].map(z=>[+z[1],-z[2],z[3],off+z.index]);if(p.length!==10||p[0][2]!=="m"||p.slice(1).some(z=>z[2]!=="l"))throw Error("convergence count");let values=[];for(let i=0;i<p.length;i++){let [x,y,op,o]=p[i],n=cv(x,c.x),v=cv(y,a.y);values.push(v);rows.push([a.id,i,o,x,y,fmt(n),100*(i+1),fmt(v),fmt(.5*1000/(c.x[1]-c.x[0])),fmt(.5*Math.abs((a.y[3]-a.y[2])/(a.y[1]-a.y[0])))].join(","));}stats.push({series_id:a.id,points:10,first:values[0],last:values[9],relative_first_to_last:values[0]/values[9]-1});}
 out[P+"digitized/figure_6_convergence.csv"]="series_id,point_index,decoded_stream_offset,source_x_top_pt,source_y_top_pt,steps_as_plotted,nominal_step_count,mean_charge_pC,step_coordinate_allowance,charge_coordinate_allowance_pC\n"+rows.join("\n")+"\n";summary.convergence=stats;
 const h=specs.spectrum,t=get(h),hr=[],hs=[];
 for(let j=0;j<h.series.length;j++){let a=h.series[j],off=t.indexOf(a.first);if(off<0)throw Error("hist path");let end=j===0?t.indexOf("89.887 -579.715 m 270.902 -579.715",off+10):j===1?t.indexOf(h.series[2].first,off+10):t.indexOf(" S Q",off);let p=[...t.slice(off,end).matchAll(/([\d.]+)\s+(-[\d.]+)\s+([ml])/g)].map(z=>[+z[1],-z[2],z[3],off+z.index]);let count=0,base=0,under=0;
 for(let i=0;i<p.length-1;i++){let [x,y,op,o]=p[i],[xx,yy,next]=p[i+1];if(next==="m")continue;if(xx<x-1e-5)throw Error("backward histogram");if(xx>x+1e-5&&Math.abs(yy-y)<1e-5){let ql=cv(x,h.x),qr=cv(xx,h.x),level=10**cv(y,h.y_log10),cls=Math.abs(y-h.floor_y_pt)<.01?"log_floor":qr<0?"negative_axis_special_entry":"visible_nonfloor";if(cls==="log_floor")base++;if(cls==="negative_axis_special_entry")under++;hr.push([j,a.voltage_candidate,count++,o,x,xx,y,fmt(ql),fmt(qr),fmt(level),cls].join(","));}else if(Math.abs(xx-x)>1e-5)throw Error("non-staircase");}
 hs.push({series:j,voltage_candidate:a.voltage_candidate,intervals:count,baseline:base,special_negative_axis:under});}
 out[P+"digitized/figure_8_alternate_intervals.csv"]="source_series,voltage_kV_candidate,interval_index,decoded_stream_offset,source_x_left_pt,source_x_right_pt,source_y_top_pt,charge_left_pC,charge_right_pC,displayed_count_level,level_class\n"+hr.join("\n")+"\n";summary.spectrum=hs;
 let totalMarkers=0;
 for(const sp of specs.charge){const u=get(sp),[start,end]=sp.range,v=u.slice(start,end),mr=[],groups={};
 for(const m of v.matchAll(/(-?[\d.]+)\s+(-?[\d.]+)\s+m\s*((?:(?:-?[\d.]+\s+){2}l\s*|(?:-?[\d.]+\s+){6}c\s*)+)/g)){
 let nums=m[0].match(/-?[\d.]+/g).map(Number),xs=nums.filter((_,i)=>!(i%2)),ys=nums.filter((_,i)=>i%2),w=Math.max(...xs)-Math.min(...xs),h=Math.max(...ys)-Math.min(...ys);
 if(w<2.50||w>2.55||h<2.50||h>2.55)continue;
 let nL=(m[0].match(/\bl\b/g)||[]).length,nC=(m[0].match(/\bc\b/g)||[]).length,shape=nC===4&&nL===0?"circle":null;
 if(nC===0){const unique=new Set(xs.map((x,i)=>x+","+ys[i])).size;shape=unique>=4?"square":unique===3?"triangle":null;}
 if(!shape)continue;let x=(Math.min(...xs)+Math.max(...xs))/2,y=sp.source_y_sign*(Math.min(...ys)+Math.max(...ys))/2,gap=shape==="circle"?.1:shape==="square"?.2:.3;let E=cv(x,sp.x),Q=10**cv(y,sp.y);groups[shape]=(groups[shape]||0)+1;mr.push([shape,gap,start+m.index,fmt(x),fmt(y),fmt(E),fmt(Q),fmt(w),fmt(h)].join(","));}
 if(groups.circle!==13||groups.square!==15||groups.triangle!==17)throw Error("marker count "+sp.panel+" "+JSON.stringify(groups));totalMarkers+=mr.length;out[P+`digitized/figure_${sp.panel}_alternate_markers.csv`]="marker_shape,gap_mm,decoded_stream_offset,source_x_top_pt,source_y_top_pt,field_kV_mm,"+sp.quantity+",marker_width_pt,marker_height_pt\n"+mr.join("\n")+"\n";summary[sp.panel]=groups;}
 return {out,summary,counts:{convergence:rows.length,histogram:hr.length,chargeMarkers:totalMarkers}};
}
const r=extract(b.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'),m.specs);
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of Object.entries(r.out)){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v);}
console.log(JSON.stringify(r.counts));
