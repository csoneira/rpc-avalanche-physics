// Phase 37: reproducible transcription of printed values, not figure digitization.
import { mkdirSync, writeFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { fileURLToPath } from 'node:url';
function generate(){
const rows=[[1,5.38,5.66],[1.2,6.16,6.50],[1.4,6.94,7.21],[1.6,7.71,7.99],[1.8,8.47,8.78],[2,9.17,9.39]];
if(rows.length!==6||new Set(rows.map(r=>r[0])).size!==6||rows.some(([g,a,b])=>!(g>0&&a>0&&b>a)))throw Error("Invalid Table 1");
const csv=(h,rs)=>h.join(",")+"\n"+rs.map(r=>r.join(",")).join("\n")+"\n";
return {
"park_et_al_2016/digitized/table_1_efficiency_working_points.csv":csv(["dataset_id","gap_mm","hv_eff_50_kV","hv_eff_95_kV","reported_voltage_error_kV"],rows.map(r=>["park_et_al_2016-01",...r,0.01])),
"park_et_al_2016/derived/table_1_nominal_fields.csv":csv(["dataset_id","gap_mm","nominal_field_50_kV_cm","nominal_field_95_kV_cm","voltage_only_field_error_kV_cm"],rows.map(([g,a,b])=>["park_et_al_2016-01",g,(10*a/g).toFixed(8),(10*b/g).toFixed(8),(0.1/g).toFixed(8)])),
"atlas_2021/digitized/section_6_3_mean_charge.csv":csv(["dataset_id","gap_mm","reference_hv_kV","instantaneous_luminosity_cm_minus2_s_minus1","mean_of_module_charge_estimates_pC","charge_uncertainty_pC"],[["atlas_2021-01",2,9.6,"1.8e34",30.4,""]])
};}
const root=resolve(dirname(fileURLToPath(import.meta.url)), '..');
for(const [path,content] of Object.entries(generate())) { const out=resolve(root,path); mkdirSync(dirname(out),{recursive:true}); writeFileSync(out,content); }
