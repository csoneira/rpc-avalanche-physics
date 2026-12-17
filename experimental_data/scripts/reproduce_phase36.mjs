#!/usr/bin/env node
import fs from 'node:fs'; import path from 'node:path'; import crypto from 'node:crypto'; import zlib from 'node:zlib'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase36_manifest.json'),'utf8'));
const b=fs.readFileSync(path.join(base,'..',m.source_path));
if(crypto.createHash('sha1').update('blob '+b.length+'\0').update(b).digest('hex')!==m.source_git_blob_sha1)throw Error('Source Git blob mismatch');
function extract(pdf,inflateBytes,latin,specs){
 const obj=id=>{let a=new RegExp("(?:^|\\n)"+id+" 0 obj\\s*").exec(pdf);if(!a)throw Error("object");let st=a.index+a[0].length;return pdf.slice(st,pdf.indexOf("endobj",st)).trimEnd()};
 function stream(id){const v=obj(id),m=/\bstream\r?\n/.exec(v),st=m.index+m[0].length,l=/\/Length\s+(\d+)( 0 R)?/.exec(v.slice(0,st)),n=l[2]?+obj(+l[1]):+l[1];return latin(inflateBytes(Uint8Array.from(v.slice(st,st+n),c=>c.charCodeAt(0))))}
 const s=stream(103);if(s.length!==409022)throw Error("stream length");
 const groups=[...s.matchAll(/q 1 0 0 -1 0 0 cm\n([\s\S]*?) S Q/g)];if(groups.length!==779)throw Error("group count");
 const out={},summary=[],P="lippmann_riegler_2004/",fmt=x=>Number(x.toPrecision(10)).toString(),median=a=>{a=[...a].sort((a,b)=>a-b);return(a[(a.length-1)>>1]+a[a.length>>1])/2};
 function points(m){if(m[1].replace(/-?[\d.]+\s+-?[\d.]+\s+[ml]\b/g,"").trim())throw Error("unsupported operation");return [...m[1].matchAll(/(-?[\d.]+)\s+(-?[\d.]+)\s+([ml])\b/g)].map(t=>[+t[1],-t[2],t[3],m.index+"q 1 0 0 -1 0 0 cm\n".length+t.index])}
 for(let a of specs){
  let [panel,time,N,start,end,origin,pr,pz,ticks,top,zoff,roff,qoff,rticks,multiplier]=a,dr=pr.map((v,k)=>(v-origin[k])/30),dz=pz.map((v,k)=>(v-origin[k])/30);
  const meanQ=ticks.reduce((v,t)=>v+t[0],0)/ticks.length,meanY=ticks.reduce((v,t)=>v+t[1],0)/ticks.length;
  const slope=ticks.reduce((v,t)=>v+(t[0]-meanQ)*(t[1]-meanY),0)/ticks.reduce((v,t)=>v+(t[0]-meanQ)**2,0),scale=-1/slope,zeroAtPr=meanY-slope*meanQ,zeroAtOrigin=zeroAtPr+origin[1]-pr[1],tickResidual=Math.max(...ticks.map(t=>Math.abs(t[1]-zeroAtPr-slope*t[0]))),qlo=(zeroAtPr-pr[1])*scale,qhi=(zeroAtPr-top)*scale;
  if(tickResidual>.08||scale<=0)throw Error("axis calibration "+panel);
  function axisResidual(off,targets){let m=groups.find(g=>g.index===off);if(!m)throw Error("axis group "+off);let p=points(m);return Math.max(...targets.map(t=>Math.min(...p.map(v=>Math.hypot(t[0]-v[0],t[1]-v[1])))))}
  const rtick=axisResidual(roff,rticks);const rv=pr.map((v,k)=>v-origin[k]),tproj=p=>((p[0]-origin[0])*rv[0]+(p[1]-origin[1])*rv[1])/(rv[0]**2+rv[1]**2),tr=rticks.map(tproj),tm=tr.reduce((a,b)=>a+b)/5,rs=tr.reduce((n,t,i)=>n+(t-tm)*(-.1+.05*i),0)/tr.reduce((n,t)=>n+(t-tm)**2,0),ri=-rs*tm,rres=Math.max(...tr.map((t,i)=>Math.abs(ri+rs*t-(-.1+.05*i))));if(rres>.0003)throw Error("radial fit");
  const ztick=axisResidual(zoff,Array.from({length:7},(_,i)=>origin.map((v,k)=>v+(pz[k]-v)*i/6)));
  const qtick=axisResidual(qoff,ticks.map(t=>[pr[0],t[1]]));
  if(Math.max(rtick,ztick,qtick)>.15)throw Error("axis source anchor mismatch "+panel+" "+[rtick,ztick,qtick]);
  let grid=[];for(let i=0;i<30;i++)for(let j=0;j<30;j++)grid.push({i,j,x:origin[0]+dr[0]*(i+.5)+dz[0]*(j+.5),y:zeroAtOrigin+dr[1]*(i+.5)+dz[1]*(j+.5)});
  let pts=new Map(),edges=[],dash=false,dashCount=0,previousEnd=start;const priorDash=[...s.slice(0,start).matchAll(/\[([^\]]*)\]\s*[\d.]+\s+d\b/g)].at(-1);if(priorDash)dash=priorDash[1].trim().length>0;
  for(let m of groups.filter(m=>m.index>=start&&m.index<end)){
   for(let ds of s.slice(previousEnd,m.index).matchAll(/\[([^\]]*)\]\s*[\d.]+\s+d\b/g))dash=ds[1].trim().length>0;
   previousEnd=m.index+m[0].length;
   let ps=points(m),prev=null;for(let p of ps){if(p[2]==="m"){prev=p;continue}if(!prev)throw Error("missing move");let u=prev,v=p;prev=p;let uk=u.slice(0,2).join(","),vk=v.slice(0,2).join(",");for(let [k,q] of [[uk,u],[vk,v]])if(!pts.has(k))pts.set(k,{p:q});edges.push({uk,vk,u,v,dash,offset:m.index});if(dash)dashCount++;}
  }
  function graph(tol){
   let adj=new Map(),full=0;
   for(let e of edges){if(e.dash)continue;let dx=e.v[0]-e.u[0],isR=Math.abs(Math.abs(dx)-Math.abs(dr[0]))<=tol,isZ=Math.abs(Math.abs(dx)-Math.abs(dz[0]))<=tol;if(!isR&&!isZ)continue;if(isR&&isZ)throw Error("edge family ambiguity");let di=isR?Math.sign(dx/dr[0]):0,dj=isZ?Math.sign(dx/dz[0]):0;full++;for(let [u,v,i,j] of [[e.uk,e.vk,di,dj],[e.vk,e.uk,-di,-dj]]){if(!adj.has(u))adj.set(u,[]);adj.get(u).push([v,i,j])}}
   let seen=new Set(),comps=[];
   for(let k of adj.keys()){if(seen.has(k))continue;let map=new Map([[k,[0,0]]]),queue=[k],bad=0;seen.add(k);while(queue.length){let u=queue.pop(),[i,j]=map.get(u);for(let [v,di,dj] of adj.get(u)){let q=[i+di,j+dj];if(map.has(v)){if(map.get(v).join()!=q.join())bad++;}else{seen.add(v);map.set(v,q);queue.push(v)}}}
    let vv=[...map.values()],mi=Math.min(...vv.map(q=>q[0])),ma=Math.max(...vv.map(q=>q[0])),mj=Math.min(...vv.map(q=>q[1])),mb=Math.max(...vv.map(q=>q[1]));
    comps.push({map,bad,span:[ma-mi+1,mb-mj+1],mi,mj,ma,mb});
   }
   comps.sort((a,b)=>b.map.size-a.map.size);let c=comps[0];if(!c||c.bad||c.span.join()!=="30,30")throw Error("main component failed "+panel+" "+tol);
   let map=new Map(),diagnostics=[];
   for(let [ci,c] of comps.entries()){
    let solutions=[];
    if(ci===0)solutions.push([-c.mi,-c.mj]);
    else if(!c.bad&&c.map.size>=3&&c.span[0]>1&&c.span[1]>1){
     for(let ii=-c.mi;ii<30-c.ma;ii++)for(let jj=-c.mj;jj<30-c.mb;jj++){
      let ok=true;for(let [k,[i,j]] of c.map){let p=pts.get(k).p,v=grid[(i+ii)*30+j+jj],q=(v.y-p[1])*scale;if(Math.abs(v.x-p[0])>.10||q<qlo-.5*scale||q>qhi+.5*scale){ok=false;break}}if(ok)solutions.push([ii,jj]);
     }
    }
    diagnostics.push({component:ci,nodes:c.map.size,span:c.span,cycle_contradictions:c.bad,translation_candidates:solutions.length});
    if(solutions.length!==1)continue;
    let [ii,jj]=solutions[0];for(let [k,[i,j]] of c.map){let support=new Set(adj.get(k).map(x=>x[0])).size;map.set(k,{i:i+ii,j:j+jj,support,main:ci===0})}
   }
   return {map,summary:{tolerance_pt:tol,full_edges:full,components:diagnostics}};
  }
  let gg=[.08,.09,.10].map(graph),primary=gg[1].map,pre=[],rejected={unstable_assignment:0,x_residual:0,low_support:0,outside_q_axis:0,duplicate_grid_cell:0};
  for(let [k,v] of primary){if(gg.some(g=>!g.map.has(k)||g.map.get(k).i!==v.i||g.map.get(k).j!==v.j)){rejected.unstable_assignment++;continue}let p=pts.get(k).p,c=grid[v.i*30+v.j],dx=p[0]-c.x,q=(c.y-p[1])*scale;
   if(Math.abs(dx)>.10){rejected.x_residual++;continue}
   if(gg.some(g=>g.map.get(k).support<2)){rejected.low_support++;continue}
   if(q<qlo-.5*scale||q>qhi+.5*scale){rejected.outside_q_axis++;continue}
   pre.push({k,p,i:v.i,j:v.j,q,dx,support:v.support,main:v.main});
  }
  let freq=new Map();for(let v of pre){let k=v.i+","+v.j;freq.set(k,(freq.get(k)||0)+1)}
  let rec=pre.filter(v=>{if(freq.get(v.i+","+v.j)!==1){rejected.duplicate_grid_cell++;return false}return true}).sort((a,b)=>a.i-b.i||a.j-b.j);
  let outer=rec.filter(v=>v.i===0||v.i===29||v.j===0||v.j===29).map(v=>v.q);
  if(!outer.length)throw Error("no exterior reference");
  let baseline=median(outer),delta=.5*scale,baseCount=rec.filter(v=>Math.abs(v.q-baseline)<=delta).length;
  let rows=["panel,time_ns,population_as_printed,r_plot_index,z_plot_index,r_signed_mm,z_mm,net_ion_density_axis_tick_units,net_ion_density_arbitrary_units,source_x_top_pt,source_y_top_pt,source_vertex_decoded_offset,projection_x_residual_pt,solid_neighbor_count,coordinate_allowance_density_axis_tick_units,baseline_like,occupancy,component_placement"];
  for(let v of rec)rows.push([panel,time,N,v.i,v.j,fmt(ri+rs*(v.i+.5)/30),fmt(.3*(v.j+.5)/30),fmt(v.q),fmt(v.q*multiplier),v.p[0],v.p[1],v.p[3],fmt(v.dx),v.support,fmt(delta),Math.abs(v.q-baseline)<=delta?1:0,"unknown",v.main?"principal_span":"unique_disconnected"].join(","));
  out[P+"digitized/figure_21"+panel+"_provisional_nodes.csv"]=rows.join("\n")+"\n";
  let raw=["panel,segment_index,group_decoded_offset,vertex_start_offset,vertex_end_offset,source_x1_top_pt,source_y1_top_pt,source_x2_top_pt,source_y2_top_pt,dashed"];
  edges.forEach((v,i)=>raw.push([panel,i,v.offset,v.u[3],v.v[3],v.u[0],v.u[1],v.v[0],v.v[1],v.dash?1:0].join(",")));
  out[P+"raw/figure_21"+panel+"_projected_segments.csv"]=raw.join("\n")+"\n";
  const extent=[Math.min(...rec.map(v=>v.q)),Math.max(...rec.map(v=>v.q))],negative=rec.filter(v=>v.q<0).length,secondary=rec.filter(v=>!v.main).length;
  const byIndex=new Map(rec.map(v=>[v.i+','+v.j,v]));let pairs=[];for(const v of rec){if(v.i>=15)continue;const w=byIndex.get((29-v.i)+','+v.j);if(!w)continue;pairs.push({sum:v.q-w.q,nonzero:Math.max(Math.abs(v.q),Math.abs(w.q))>delta});}const activePairs=pairs.filter(p=>p.nonzero);const symmetry={paired_nodes:pairs.length*2,pairs:pairs.length,nonbaseline_pairs:activePairs.length,within_two_coordinate_allowances:pairs.filter(p=>Math.abs(p.sum)<=2*delta).length,nonbaseline_within_two_allowances:activePairs.filter(p=>Math.abs(p.sum)<=2*delta).length,maximum_abs_difference_axis_tick_units:Math.max(0,...pairs.map(p=>Math.abs(p.sum))),rms_difference_nonbaseline_axis_tick_units:activePairs.length?Math.sqrt(activePairs.reduce((a,p)=>a+p.sum**2,0)/activePairs.length):null};summary.push({symmetry,multiplier,density_range_arbitrary_units:extent.map(v=>v*multiplier),density_coordinate_allowance_arbitrary_units:delta*multiplier,negative_beyond_allowance:rec.filter(v=>v.q < -delta).length,peak_node:rec.reduce((a,b)=>a.q>b.q?a:b).p.slice(0,2),positive_beyond_allowance:rec.filter(v=>v.q>delta).length,panel,time_ns:time,population_as_printed:N,raw_segments:edges.length,dashed_segments:dashCount,unique_projected_endpoints:pts.size,graph_runs:gg.map(g=>g.summary),nodes:rec.length,secondary_nodes:secondary,unresolved_grid_cells:900-rec.length,rejected,density_range_axis_tick_units:extent,negative_nodes:negative,baseline_estimate_axis_tick_units:baseline,baseline_like_nodes:baseCount,outer_nodes:outer.length,q_axis_range_tick_units:[qlo,qhi],q_tick_fit_max_residual_pt:tickResidual,axis_tick_source_residuals_pt:{r:rtick,z:ztick,q:qtick},density_coordinate_allowance_axis_tick_units:delta,maximum_abs_x_residual_pt:Math.max(...rec.map(v=>Math.abs(v.dx))),radial_fit_mm:[ri,rs],radial_tick_max_residual_mm:rres,dr,dz,q_scale_tick_units_per_pt:scale,q_zero_y_at_r_max_z0:zeroAtPr});
  let all=edges.flatMap(e=>[e.u,e.v]),xmin=Math.min(...all.map(p=>p[0])),xmax=Math.max(...all.map(p=>p[0])),ymin=Math.min(...all.map(p=>p[1])),ymax=Math.max(...all.map(p=>p[1])),S=Math.min(410/(xmax-xmin),285/(ymax-ymin)),X=x=>45+(x-xmin)*S,Y=y=>75+(y-ymin)*S;
  let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="460" viewBox="0 0 1000 460"><rect width="1000" height="460" fill="white"/><g font-family="sans-serif"><text x="500" y="24" text-anchor="middle" font-size="17">Fig. 21${panel}: provisional recovered plotting nodes | t=${time} ns | N=${N}</text><text x="250" y="53" text-anchor="middle" font-size="14">Native vector reconstruction and recovered endpoints</text><text x="735" y="53" text-anchor="middle" font-size="14">Inferred plotting lattice; net ion density [a.u.]</text></g><g stroke="#aaa" stroke-width="0.65" fill="none">`;
  for(let e of edges)svg+=`<path d="M${fmt(X(e.u[0]))} ${fmt(Y(e.u[1]))}L${fmt(X(e.v[0]))} ${fmt(Y(e.v[1]))}"${e.dash?' stroke-dasharray="2 2"':''}/>`;
  svg+='</g><g fill="#1b5b95">';for(let v of rec)svg+=`<circle cx="${fmt(X(v.p[0]))}" cy="${fmt(Y(v.p[1]))}" r="0.9"/>`;svg+='</g><rect x="495" y="75" width="450" height="300" fill="#ddd"/>';
  function color(q){let f=Math.min(1,Math.abs(q)/Math.max(1e-12,Math.abs(qlo),Math.abs(qhi)));return q<0?`rgb(255,${Math.round(255-190*f)},${Math.round(255-190*f)})`:`rgb(${Math.round(255-210*f)},${Math.round(255-150*f)},255)`}
  for(let v of rec)svg+=`<rect x="${495+v.j*15}" y="${75+(29-v.i)*10}" width="15" height="10" fill="${color(v.q)}"><title>${fmt(v.q*multiplier)} a.u.</title></rect>`;
  svg+=`<rect x="495" y="75" width="450" height="300" fill="none" stroke="black"/><g font-family="sans-serif" font-size="12" text-anchor="middle"><text x="495" y="390">0</text><text x="945" y="390">0.3</text><text x="720" y="408">z [mm]</text><text x="479" y="79">${(ri+rs).toFixed(3)}</text><text x="479" y="379">${ri.toFixed(3)}</text><text transform="translate(456 225) rotate(-90)">signed r [mm]</text><text x="250" y="392">Blue: retained projected endpoints; grey: source segments</text><text x="250" y="411">Not a source image or full independent validation</text><text x="720" y="430">red: negative; white: 0; blue: positive; grey: unresolved</text><text x="500" y="449">Recovered range ${fmt(extent[0]*multiplier)} to ${fmt(extent[1]*multiplier)} a.u.; ${rec.length}/900 grid cells</text></g></svg>\n`;
  out[P+"validation/figure_21"+panel+"_provisional_grid.svg"]=svg;
 }
 return {out,summary,total:summary.reduce((n,x)=>n+x.nodes,0)};
}
const r=extract(b.toString('latin1'),a=>zlib.inflateSync(a),a=>Buffer.from(a).toString('latin1'),m.specs);
if(r.total!==m.counts.new_primary_representation_rows||JSON.stringify(r.summary)!==JSON.stringify(m.summary))throw Error('reproduction mismatch');
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of Object.entries(r.out)){let target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v);}
console.log('Regenerated',r.total,'provisional lattice nodes and',r.summary.reduce((n,x)=>n+x.raw_segments,0),'raw projected segments');
