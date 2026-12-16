#!/usr/bin/env node
// Phase 24 source-vector extraction. Requires Node built-ins only.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase24_manifest.json'),'utf8'));
const b=fs.readFileSync(path.join(base,'..',m.source_path));
if(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==m.source_git_blob_sha1)throw Error('Source Git blob mismatch');
function extract(pdf,inflateBytes,latin,specs){
 const P="lippmann_riegler_2004/",out={},summary=[],fmt=x=>Number(x.toPrecision(12)).toString(),cv=(v,a)=>a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0]);
 const obj=id=>{let a=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!a)throw Error("missing object "+id);let st=a.index+a[0].length;return pdf.slice(st,pdf.indexOf("endobj",st)).trimEnd()};
 function stream(id){const v=obj(id),m=/\bstream\r?\n/.exec(v);const h=m.index+m[0].length;let l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,h));let len=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(h,h+len),c=>c.charCodeAt(0))))}
 if(!/\/Contents 29 0 R/.test(obj(27)))throw Error("page content identity");
 const s=stream(29);if(!s.includes("(Townsend and Attachment)")||!s.includes("(Drift Velocity [mm/ns])"))throw Error("source labels");
 let total=0;
 for(const sp of specs){
   const rows=[],ss=[];
   for(const [id,mix,observable,offset,n,style] of sp.curves){
     if(!s.startsWith("q 1 0 0 -1 0 0 cm\n",offset))throw Error("path start "+offset);
     const start=offset+"q 1 0 0 -1 0 0 cm\n".length,end=s.indexOf(" S Q",start),raw=s.slice(start,end);
     if(raw.replace(/-?[\d.]+\s+-?[\d.]+\s+[ml]\b/g,"").trim())throw Error("unexpected operations "+offset);
     const pts=[...raw.matchAll(/(-?[\d.]+)\s+(-?[\d.]+)\s+([ml])\b/g)].map(z=>[+z[1],+z[2],z[3],start+z.index]);
     if(pts.length!==n||pts[0][2]!=="m")throw Error("vertex count "+id+" "+pts.length);
     let segment=-1,vis=0,vals=[],fields=[];
     for(let i=0;i<pts.length;i++){const [x,yn,op,sourceOffset]=pts[i],y=-yn;
       if(op==="m")segment++;
       const E0=cv(x,sp.x),E=sp.x_scale==="log10"?10**E0:E0,value=cv(y,sp.y);
       const [x0,y0,x1,y1]=sp.bounds,inside=x>=x0&&x<=x1&&y>=y0&&y<=y1;if(inside)vis++;
       fields.push(E);vals.push(value);
       const dx=.5*Math.abs((sp.x[3]-sp.x[2])/(sp.x[1]-sp.x[0])),dy=.5*Math.abs((sp.y[3]-sp.y[2])/(sp.y[1]-sp.y[0]));
       const eb=sp.x_scale==="log10"?E*(10**dx-1):dx;
       rows.push([sp.figure,id,mix,observable,i,segment,op,29,offset,sourceOffset,x,yn,fmt(y),fmt(E),fmt(value),fmt(eb),fmt(dy),inside?1:0].join(","));
     }
     ss.push({series_id:id,gas_mix:mix,quantity:observable,vertices:n,subpaths:segment+1,within_nominal_plot_box:vis,min_field_kV_cm:Math.min(...fields),max_field_kV_cm:Math.max(...fields),min_axis_value:Math.min(...vals),max_axis_value:Math.max(...vals)});
   }
   total+=rows.length;out[P+`digitized/figure_${sp.figure}_transport.csv`]="figure,series_id,gas_mix,observable,vertex_index,subpath_index,pdf_operator,content_object,path_offset,decoded_stream_offset,source_x_pt,source_y_negative_pt,source_y_top_pt,field_kV_cm,value_as_plotted,field_coordinate_allowance_kV_cm,y_coordinate_allowance_as_plotted,within_nominal_plot_box\n"+rows.join("\n")+"\n";
   summary.push({figure:sp.figure,rows:rows.length,series:ss});
 }
 const drift=specs.find(z=>z.figure==="4a"),markerRows=[];
 function circleMatches(segment,off,negative,kind,mix){let result=[];
   for(const m of segment.matchAll(/(-?[\d.]+)\s+(-?[\d.]+)\s+m\s+(?:(?:-?[\d.]+\s+){6}c\s*){4}/g)){
     const nums=[...m[0].matchAll(/-?[\d.]+/g)].map(z=>+z[0]),xs=nums.filter((_,i)=>i%2===0),ys=nums.filter((_,i)=>i%2===1),x=(Math.min(...xs)+Math.max(...xs))/2,yy=(Math.min(...ys)+Math.max(...ys))/2,y=negative?-yy:yy;
     if(x<420||x>433||y<205||y>240)continue;
     result.push([kind,mix,off+m.index,x,y]);
   }
   return result;
 }
 const fillMarkers=circleMatches(s.slice(35000,37600),35000,false,"filled_circle","binary_mixture_candidate_90_10"),openMarkers=circleMatches(s.slice(35000,37600),35000,true,"open_circle","binary_mixture_97_3");
 if(fillMarkers.length!==5||openMarkers.length!==5)throw Error("circle count "+fillMarkers.length+" "+openMarkers.length);
 const sq=/449\.559 219\.711 m\s+448\.035 219\.711 l\s+448\.035 222\.766 l\s+451\.086 222\.766 l\s+451\.086 219\.711 l\s+449\.559 219\.711 l f\*/.exec(s);
 if(!sq)throw Error("square missing");
 for(const [kind,mix,offset,x,y] of [...fillMarkers,...openMarkers,["filled_square","96.9/3/0.1",sq.index,(448.035+451.086)/2,(219.711+222.766)/2]]){
   markerRows.push([markerRows.length,kind,mix,29,offset,x,y,fmt(cv(x,drift.x)),fmt(cv(y,drift.y)),"experimental_secondary",kind==="filled_circle"?"mixture_assignment_pending":"caption_or_legend"].join(","));
 }
 out[P+"digitized/figure_4a_experimental_markers.csv"]="marker_index,marker_shape,gas_mix,content_object,decoded_stream_offset,source_x_pt,source_y_top_pt,field_kV_cm,drift_velocity_axis_value,evidence_kind,assignment_status\n"+markerRows.join("\n")+"\n";
 let glyph=null;const font=obj(31),to=/\/ToUnicode (\d+) 0 R/.exec(font);if(to){glyph=stream(+to[1]).slice(0,2000);}
 return {out,summary,total,markers:markerRows.length,glyph,markerRows};
}
const r=extract(b.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'),m.specs);
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of Object.entries(r.out)){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v);}
console.log('Regenerated',r.total,'curve vertices and',r.markers,'experimental markers');
