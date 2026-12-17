// Phase 39: reproducible generation from manually transcribed printed values. No curve digitization.
import {readFileSync,mkdirSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
function generate(raw,rawFit,prior) {
 const parse=s=>s.trim().split("\n").slice(1).map(l=>l.split(",").map(Number));
 const rows=parse(raw).sort((a,b)=>a[0]-b[0]), fits=parse(rawFit).sort((a,b)=>a[0]-b[0]);
 const prev=prior.trim().split("\n").slice(1).map(l=>l.split(",")).map(r=>[+r[1],+r[3]]);
 const csv=(h,rs)=>h.join(",")+"\n"+rs.map(r=>r.join(",")).join("\n")+"\n";
 if(rows.length!==6||fits.length!==6||new Set(rows.map(r=>r[0])).size!==6)throw Error("row count or uniqueness");
 for(let i=0;i<6;i++){let [g,v,e,q,u,v0,s]=rows[i], [gf,k,a,vf,slide]=fits[i];if(![g,v,e,q,u,v0,s,gf,k,a,vf,slide].every(Number.isFinite)||g!==gf||v0!==vf||!(g>0&&v>0&&q>0&&u>0&&k>0&&a>0)||s!==28||slide!==27-i||e!==(g===1.2?94:95))throw Error("source check");}
 const diff=rows.map(([g,v])=>[g,v,prev.find(p=>p[0]===g)?.[1]]).filter(r=>Math.abs(r[1]-r[2])>1e-8);
 if(diff.length!==1||diff[0][0]!==1.8||Math.abs(diff[0][1]-8.77)>1e-8||Math.abs(diff[0][2]-8.78)>1e-8)throw Error("unexpected voltage comparison");
 return {
 "park_et_al_2016/digitized/conference_slide28_mean_charge.csv":csv(["dataset_id","gap_mm","hv_kV_as_printed","efficiency_percent_as_reported","threshold_mV","mean_pickup_charge_pC","reported_plus_minus_pC","source_slide"],rows.map(([g,v,e,q,u,v0,s])=>["park_et_al_2016-03",g,v,e,1,q,u,s])),
 "park_et_al_2016/auxiliary/conference_slides22_27_charge_fit.csv":csv(["dataset_id","gap_mm","K_pC","a_per_kV","V0_kV","source_slide"],fits.map(r=>["park_et_al_2016-04",...r])),
 "park_et_al_2016/derived/conference_slide28_nominal_fields.csv":csv(["dataset_id","gap_mm","hv_kV_as_printed","nominal_field_kV_cm"],rows.map(([g,v])=>["park_et_al_2016-03",g,v,(10*v/g).toFixed(8)]))
 };
}
const root=resolve(dirname(fileURLToPath(import.meta.url)),'..');
const read=p=>readFileSync(resolve(root,p),'utf8');
for(const [p,c] of Object.entries(generate(read('park_et_al_2016/raw/conference_slide28_transcription.csv'),read('park_et_al_2016/raw/conference_slides22_27_fit_transcription.csv'),read('park_et_al_2016/digitized/table_1_efficiency_working_points.csv')))){let out=resolve(root,p);mkdirSync(dirname(out),{recursive:true});writeFileSync(out,c);}
