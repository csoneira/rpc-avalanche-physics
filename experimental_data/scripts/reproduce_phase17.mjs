#!/usr/bin/env node
// Usage: node experimental_data/scripts/reproduce_phase17.mjs [output_directory]
// Node.js built-ins only; validates pinned Git blob hashes before regenerating.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const manifest=JSON.parse(fs.readFileSync(path.join(base,'phase17_manifest.json'),'utf8'));
const inputs={};
for(const [p,sha] of Object.entries(manifest.inputs_git_blob_sha1)){
 const raw=fs.readFileSync(path.join(base,p));
 const actual=crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex');
 if(actual!==sha)throw Error('Git blob mismatch: '+p);
 inputs[p]=p.endsWith('.png')?raw.toString('base64'):raw.toString('utf8');
}
function analyse(inputs) {
  const L="lippmann_2003_thesis/", R="rcc_2026/";
  const csv=s=>{let [h,...lines]=s.trim().split(/\r?\n/);const keys=h.split(",");return lines.map(l=>Object.fromEntries(l.split(",").map((v,i)=>[keys[i],v])))};
  const num=x=>{let v=Number(x);if(x===""||!Number.isFinite(v))throw Error("Non-numeric input");return v};
  const fmt=x=>typeof x==="number"?Number(x.toPrecision(10)).toString():x;
  const encode=(keys,rows)=>keys.join(",")+"\n"+rows.map(row=>keys.map(k=>fmt(row[k])).join(",")).join("\n")+"\n";
  const trap=(x,y)=>x.slice(1).reduce((a,v,i)=>{if(v<x[i]-1e-10)throw Error("nonmonotonic profile");return a+(v-x[i])*(y[i+1]+y[i])/2},0);
  if(trap([0,1,2],[0,1,2])!==2 || trap([0,1],[5,5])!==5)throw Error("integration self-test");
  const rec=JSON.parse(inputs["phase16_manifest.json"]).records;
  const out={}, stats=[], marks=[];
  for(const panel of "abcdefg"){
    const rows=csv(inputs[L+`digitized/figure_6_12${panel}_full.csv`]),m=rec.find(x=>x.figure==="6.12"+panel);
    if(rows.length!==m.full_vertex_count)throw Error("row count mismatch");
    const groups={};for(const row of rows){if(row.panel!==panel||num(row.snapshot_time_ns)!==m.snapshot_time_ns)throw Error("panel/time mismatch");(groups[row.observable]??=[]).push(row)}
    const s={panel,time_ns:m.snapshot_time_ns};let span;
    for(const obs of ["electrons","positive_ions","negative_ions","axial_field"]){
      const g=groups[obs],cal=m.series.find(z=>z.observable===obs);
      if(!g||g.length!==cal.full_vertex_count)throw Error("series count");
      for(let j=0;j<g.length;j++){const row=g[j];if(num(row.vertex_index)!==j||num(row.pdf_path_index)!==cal.path||row.x_unit!=="mm"||row.y_unit!==cal.y_unit)throw Error("path metadata");for(const [raw,physical,axis] of [["x_pt","x_value",cal.axis_x],["y_pt","y_value",cal.axis_y]]){let v=axis[2]+(num(row[raw])-axis[0])*(axis[3]-axis[2])/(axis[1]-axis[0]);if(Math.abs(v-num(row[physical]))>1e-8*Math.max(1,Math.abs(v)))throw Error("calibration mismatch")}}
      const x=g.map(z=>num(z.x_value)),y=g.map(z=>num(z.y_value)),a=trap(x,y);
      const width=x.at(-1)-x[0];if(span===undefined)span=width;else if(Math.abs(span-width)>1e-7)throw Error("unequal profile extents");
      if(obs==="axial_field"){const lo=y.indexOf(Math.min(...y)),hi=y.indexOf(Math.max(...y));Object.assign(s,{visible_span_mm:width,field_min_kV_mm:y[lo],field_max_kV_mm:y[hi],field_min_z_mm:x[lo],field_max_z_mm:x[hi],field_integral_visible_kV:a,field_mean_visible_kV_mm:a/width,field_span_kV_mm:y[hi]-y[lo],field_mean_relative_to_nominal:a/width/5,field_y_coordinate_bound_kV_mm:0.5*Math.abs((cal.axis_y[3]-cal.axis_y[2])/(cal.axis_y[1]-cal.axis_y[0]))});marks.push({panel,lo:g[lo],hi:g[hi],cal});}
      else {s[obs+"_profile_integral_charges_mm_per_step"]=a;s[obs+"_population_proxy"]=a/(2/500);}
    }
    stats.push(s);
  }
  out[L+"derived/figure_6_12_spatial_diagnostics.csv"]=encode(Object.keys(stats[0]),stats);
  // Match by series and calibrated field, never by row number (0.5 mm panel has an unmatched point).
  const a=csv(inputs[R+"digitized/figure_17a.csv"]),b=csv(inputs[R+"digitized/figure_17b.csv"]),matches=[],unmatched=[];
  for(const t of a){const cand=b.filter(p=>p.series_id===t.series_id&&Math.abs(num(p.electric_field_kV_cm)-num(t.electric_field_kV_cm))<0.002);
    if(cand.length===0){unmatched.push(t);continue}if(cand.length!==1)throw Error("ambiguous match");const p=cand[0],qt=num(t.mean_total_charge_pC),qi=num(p.mean_prompt_charge_pC),ut=num(t.y_digitization_bound),ui=num(p.y_digitization_bound);
    if(qi<=ui||qt<=ut)throw Error("nonpositive ratio interval");
    matches.push({series_id:t.series_id,total_point_index:num(t.point_index),induced_point_index:num(p.point_index),total_field_kV_cm:num(t.electric_field_kV_cm),induced_field_kV_cm:num(p.electric_field_kV_cm),matched_field_kV_cm:(num(t.electric_field_kV_cm)+num(p.electric_field_kV_cm))/2,total_mean_pC:qt,induced_mean_pC:qi,ratio_of_means:qt/qi,ratio_lower_y_coordinate_only:(qt-ut)/(qi+ui),ratio_upper_y_coordinate_only:(qt+ut)/(qi-ui)});
  }
  if(a.length!==39||b.length!==38||matches.length!==38||unmatched.length!==1||new Set(matches.map(z=>z.series_id+":"+z.induced_point_index)).size!==b.length)throw Error("unexpected coverage");
  out[R+"derived/figure_17_matched_charge_means.csv"]=encode(Object.keys(matches[0]),matches);
  // Source-aligned overlay. PDF crop is [137,105,446,658], compact PNG is 240 x 430.
  const X=x=>((num(x)-137)*240/309).toFixed(3),Y=y=>((num(y)-105)*430/553).toFixed(3);
  const marker=(p,color)=>`<circle cx="${X(p.x_pt)}" cy="${Y(p.y_pt)}" r="2.4" fill="none" stroke="${color}" stroke-width="1.1"/>`;
  let svg=`<svg xmlns="http://www.w3.org/2000/svg" width="480" height="944" viewBox="0 0 240 472"><rect width="240" height="472" fill="white"/><image width="240" height="430" href="data:image/png;base64,${inputs[L+"figures/figure_6_12_source_preview.png"]}"/>`;
  for(const z of marks){let [x0,x1]=z.cal.axis_x;let [y0,y1,v0,v1]=z.cal.axis_y;const yy=y0+(5-v0)*(y1-y0)/(v1-v0);svg+=`<path d="M${X(x0)} ${Y(yy)}H${X(x1)}" fill="none" stroke="#0068a8" stroke-dasharray="2 2" stroke-width="0.6"/>${marker(z.lo,"#bf2200")}${marker(z.hi,"#087d38")}`;}
  svg+='<g font-family="sans-serif" font-size="7" fill="#222"><text x="5" y="440">Fig. 6.12: extrema of displayed axial-field paths</text><text x="5" y="451" fill="#bf2200">Red: minimum</text><text x="83" y="451" fill="#087d38">Green: maximum</text><text x="5" y="462" fill="#0068a8">Dashed blue: nominal 5 kV/mm (not a fit)</text></g></svg>\n';
  out[L+"validation/figure_6_12_field_extrema_overlay.svg"]=svg;
  // Derived ratio plot, explicitly NOT an overlay on the original source.
  let plot='<svg xmlns="http://www.w3.org/2000/svg" width="760" height="450" viewBox="0 0 760 450"><rect width="760" height="450" fill="white"/><g font-family="sans-serif" fill="#172333" font-size="13"><text x="60" y="26" font-size="18">RCC Figure 17: ratio of all-event mean charges</text><text x="60" y="44">Derived from matched plotted markers; not the Figure 18 event-wise ratio</text>';
  const px=x=>60+(x-44)*660/46,py=y=>380-y*320/40;
  for(let y=0;y<=40;y+=5)plot+=`<path d="M60 ${py(y)}H720" stroke="#dde2e8"/><text x="51" y="${py(y)+4}" text-anchor="end">${y}</text>`;
  for(let x=45;x<=90;x+=5)plot+=`<path d="M${px(x)} 60V380" stroke="#edf0f3"/><text x="${px(x)}" y="400" text-anchor="middle">${x}</text>`;
  plot+='<path d="M60 60V380H720" fill="none" stroke="#172333"/><text x="390" y="424" text-anchor="middle">Applied field (kV/cm)</text><text transform="translate(15 220) rotate(-90)" text-anchor="middle">Mean total / mean induced</text>';
  const colors={"gap_2mm":"#1c628e","gap_1mm":"#ae5420","gap_0.5mm":"#398344"};
  let j=0;for(const [id,color] of Object.entries(colors)){const g=matches.filter(z=>z.series_id===id);
    plot+=`<polyline points="${g.map(z=>`${px(z.matched_field_kV_cm)},${py(z.ratio_of_means)}`).join(" ")}" fill="none" stroke="${color}" stroke-width="1.5"/>`;
    for(const z of g)plot+=`<path d="M${px(z.matched_field_kV_cm)} ${py(z.ratio_lower_y_coordinate_only)}V${py(z.ratio_upper_y_coordinate_only)}" stroke="${color}"/><circle cx="${px(z.matched_field_kV_cm)}" cy="${py(z.ratio_of_means)}" r="3" fill="${color}"/>`;
    plot+=`<text x="${470+j*78}" y="77" fill="${color}">${id.replace("gap_","")}</text>`;j++;
  }plot+='</g></svg>\n';out[R+"validation/figure_17_ratio_of_means.svg"]=plot;
  return {out,stats,matches,unmatched};
}
const {out}=analyse(inputs);
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of Object.entries(out)){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v);}
console.log('Regenerated',Object.keys(out).length,'derived artifacts');
