#!/usr/bin/env node
// Regenerate recorded manual transcriptions; does not extract original PDFs.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase18_manifest.json'),'utf8'));
const inputs={};
for(const [p,sha] of Object.entries(m.inputs_git_blob_sha1)){
 const raw=fs.readFileSync(path.join(base,p));
 if(crypto.createHash('sha1').update('blob '+raw.length+'\0').update(raw).digest('hex')!==sha)throw Error('Git blob mismatch '+p);
 inputs[p]=raw.toString('utf8');
}
function analyse(m,a,b){
const t=m.transcription,R="rigoletti_et_al_2023/",L="lippmann_2003_thesis/",C="rcc_2026/",out={};
const csv=(h,rows)=>h.join(",")+"\n"+rows.map(row=>row.map(v=>v==null?"":String(v).includes(",")?'"'+String(v).replace(/"/g,'""')+'"':String(v)).join(",")).join("\n")+"\n";
const ref=a.trim().split(/\r?\n/)[1].split(",");
if(ref[0]!==t.rigoletti[0][0]||t.rigoletti[0].slice(2).some((v,i)=>v!==+ref[i+1]))throw Error("Table 2 vs Table 3 reference mismatch");
const s=b.trim().split(/\r?\n/).slice(1).map(z=>z.split(","));
if(s.length!==t.snapshots.length||t.snapshots.some((z,i)=>z[0]!==s[i][0]||z[1]!==+s[i][1]||z[2]!==+s[i][2]))throw Error("duplicate snapshot mismatch");
out[R+"digitized/table_2.csv"]=csv(["gas_mixture_label","co2_pct_as_labelled","time_resolution_ns","cluster_size_2p5cm","time_over_threshold_ns","tot_error_ns","streamer_pct","streamer_error_pct","mean_avalanche_charge_pC","avalanche_charge_error_pC","mean_streamer_charge_pC","streamer_charge_error_pC","duplicate_reference"],t.rigoletti.map((v,i)=>[...v,i===0?"table_3_standard":""]));
out[L+"digitized/figure_6_21a_printed_means.csv"]=csv(["voltage_kV","gap_mm","nominal_field_kV_cm","mean_total_signal_charge_pC"],t.isobutane.map(([v,q])=>[v,.3,+(10*v/.3).toFixed(8),q]));
out[L+"digitized/figure_7_9_cross_reference.csv"]=csv(["panel","time_ns","electron_population_as_printed","local_alpha_eff_min_or_bound_per_cm","relation","source_prose_summary","duplicate_dataset"],t.snapshots.map(z=>[...z,"lippmann_riegler_2004-phase06-23"]));
out[C+"digitized/preprint_v1_fig15_16_printed_stats.csv"]=csv(["figure","observable","unit","entries_as_printed","mean_as_printed","mean_plusminus_as_printed","std_dev_as_printed","std_dev_plusminus_as_printed","overflow_as_printed"],t.rcc);
function plot(title,subtitle,xlabel,ylabel,xmin,xmax,xticks,rows){const X=x=>65+(x-xmin)*650/(xmax-xmin),Y=y=>370-y*75;let v=`<svg xmlns="http://www.w3.org/2000/svg" width="760" height="440" viewBox="0 0 760 440"><rect width="760" height="440" fill="white"/><g font-family="sans-serif" font-size="13" fill="#213042"><text x="65" y="24" font-size="18">${title}</text><text x="65" y="44">${subtitle}</text>`;
for(let y=0;y<=4;y++)v+=`<path d="M65 ${Y(y)}H715" stroke="#e1e6eb"/><text x="56" y="${Y(y)+4}" text-anchor="end">${y}</text>`;
for(const x of xticks)v+=`<path d="M${X(x)} 70V370" stroke="#edf0f3"/><text x="${X(x)}" y="390" text-anchor="middle">${x}</text>`;
v+=`<path d="M65 70V370H715" fill="none" stroke="#213042"/><text x="390" y="416" text-anchor="middle">${xlabel}</text><text transform="translate(17 220) rotate(-90)" text-anchor="middle">${ylabel}</text>`;
for(const [x,y,e] of rows){if(e!=null)v+=`<path d="M${X(x)} ${Y(y-e)}V${Y(y+e)}M${X(x)-4} ${Y(y-e)}h8M${X(x)-4} ${Y(y+e)}h8" stroke="#226b91"/>`;v+=`<circle cx="${X(x)}" cy="${Y(y)}" r="4.3" fill="#226b91"/>`;}return v+"</g></svg>\n";}
out[R+"validation/table_2_avalanche_means_reconstructed.svg"]=plot("Rigoletti et al. (2023), Table 2","Printed means at distinct working points; not source-image evidence","CO2 concentration as labelled (%)","Mean avalanche prompt charge (pC)",-3,53,[0,10,20,30,40,50],t.rigoletti.map(z=>[z[1],z[8],z[9]]));
out[L+"validation/figure_6_21a_printed_means_reconstructed.svg"]=plot("Lippmann (2003), Fig. 6.21a","Pure isobutane, 0.3 mm gap; printed numerical means","Nominal field (kV/cm)","Mean total signal charge (pC)",77,96,[80,85,90,95],t.isobutane.map(z=>[10*z[0]/.3,z[1],null]));return out;}
const out=analyse(m,inputs['rigoletti_et_al_2023/digitized/table_3.csv'],inputs['lippmann_riegler_2004/digitized/figure_23_snapshots.csv']);
const dest=process.argv[2]?path.resolve(process.argv[2]):base;
for(const [p,v] of Object.entries(out)){const target=path.join(dest,p);fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,v);}
console.log('Regenerated',Object.keys(out).length,'artifacts; duplicate checks passed');
