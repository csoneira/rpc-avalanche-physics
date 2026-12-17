#!/usr/bin/env node
// Phase 27: full stochastic signal trajectories and spatial-source inventory.
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase27_manifest.json'),'utf8'));
const b=fs.readFileSync(path.join(base,'..',m.source_path));
if(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==m.source_git_blob_sha1)throw Error('Source Git blob mismatch');
function extract(pdf,inflateBytes,latin,specs,surfaceSpecs){
 const P="lippmann_riegler_2004/",out={},summary=[],fmt=x=>Number(x.toPrecision(11)).toString(),cv=(v,a)=>a[2]+(v-a[0])*(a[3]-a[2])/(a[1]-a[0]);
 const obj=id=>{let a=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!a)throw Error("missing object "+id);let st=a.index+a[0].length;return pdf.slice(st,pdf.indexOf("endobj",st)).trimEnd()};
 function stream(id){const v=obj(id),m=/\bstream\r?\n/.exec(v);const h=m.index+m[0].length;let l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,h));let len=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(h,h+len),c=>c.charCodeAt(0))))}
 if(!obj(67).includes("/Contents 69 0 R"))throw Error("page identity");const s=stream(69);let total=0;
 for(const sp of specs){const rows=[],cross=[],series=[];const xb=.5*Math.abs((sp.x[3]-sp.x[2])/(sp.x[1]-sp.x[0])),yb=10**(.5*Math.abs((sp.y_log10[3]-sp.y_log10[2])/(sp.y_log10[1]-sp.y_log10[0])));let duplicate=0;
 for(let j=0;j<sp.paths.length;j++){let [off,n,nm]=sp.paths[j],start=off+"q 1 0 0 -1 0 0 cm\n".length,end=s.indexOf(" S Q",start);if(!s.startsWith("q 1 0 0 -1 0 0 cm\n",off))throw Error("path start");let raw=s.slice(start,end);if(raw.replace(/-?[\d.]+\s+-?[\d.]+\s+[ml]\b/g,"").trim())throw Error("unexpected operation");
 const pts=[...raw.matchAll(/(-?[\d.]+)\s+(-?[\d.]+)\s+([ml])\b/g)].map(z=>[+z[1],-z[2],z[3],start+z.index]);
 if(pts.length!==n||pts.filter(z=>z[2]==="m").length!==nm)throw Error("count "+sp.panel+" "+j);
 let sub=-1,previous=null,values=[],times=[];
 for(let i=0;i<pts.length;i++){const [x,y,op,o]=pts[i],t=cv(x,sp.x),l=cv(y,sp.y_log10),Q=10**l;
 if(op==="m")sub++;
 if(previous&&x<previous.x-1e-8)throw Error("time reversal");
 const repeated=previous&&x===previous.x&&y===previous.y?1:0;duplicate+=repeated;
 rows.push([sp.panel,j,i,sub,op,o,x,y,fmt(t),fmt(Q),fmt(xb),fmt(yb),Math.abs(y-sp.y_log10[0])<.001?1:0,repeated].join(","));
 if(previous&&op==="l"&&l!==previous.l){for(const threshold of [.01,.02,.04,.08]){let lt=Math.log10(threshold);if(previous.l<lt&&l>=lt){let t0=previous.t+(t-previous.t)*(lt-previous.l)/(l-previous.l);cross.push([sp.panel,j,threshold,fmt(t0),i-1,i].join(","));}}}
 previous={x,y,t,l};values.push(Q);times.push(t);}
 series.push({path_index:j,rows:n,subpaths:nm,t_min:Math.min(...times),t_max:Math.max(...times),q_min:Math.min(...values),q_max:Math.max(...values)});
 }
 total+=rows.length;out[P+`digitized/figure_${sp.panel}_full.csv`]="panel,source_path_index,vertex_index,subpath_index,pdf_operator,decoded_stream_offset,source_x_top_pt,source_y_top_pt,time_ns_as_plotted,induced_charge_pC,time_coordinate_allowance_ns,charge_multiplicative_allowance,at_lower_plot_boundary,repeat_previous_coordinate\n"+rows.join("\n")+"\n";
 out[P+`derived/figure_${sp.panel}_threshold_crossings.csv`]="panel,source_path_index,threshold_pC,time_ns_as_plotted,segment_start_vertex,segment_end_vertex\n"+cross.join("\n")+"\n";
 summary.push({panel:sp.panel,rows:rows.length,repeated_adjacent_coordinates:duplicate,threshold_crossing_rows:cross.length,series,threshold20_times:cross.map(z=>z.split(",")).filter(z=>+z[2]===.02).map(z=>+z[3])});
 }
 const inventory=[];
 for(const a of surfaceSpecs){if(!obj(a.page_object).includes("/Contents "+a.content+" 0 R"))throw Error("surface page");const u=stream(a.content);if(!u.slice(a.caption_offset,a.caption_offset+80).includes("("+a.figure+".)"))throw Error("caption location "+a.figure);inventory.push({...a,decoded_stream_length:u.length,stroke_groups:(u.match(/ S Q/g)||[]).length,fill_operations:(u.match(/ f\*/g)||[]).length,physical_grid_recovered:false});}
 out[P+"surface_extraction_inventory.json"]=JSON.stringify(inventory,null,2)+"\n";
 return {out,summary,total,inventory};
}
const r=extract(b.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'),m.figure13.specs,m.surfaceSpecs);
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of Object.entries(r.out)){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v);}
console.log('Regenerated',r.total,'vertices, threshold diagnostics and spatial source inventory');
