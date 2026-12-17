// Phase 38: transcription of published summary values; not figure digitization.
import {mkdirSync,writeFileSync} from 'node:fs';
import {dirname,resolve} from 'node:path';
import {fileURLToPath} from 'node:url';
function generate(){const rows=[[4,1,2,27,150,1.3,1.5,10],[6,0.66,1,20,100,1.0,0.9,10]];if(rows.length!==2||rows.some(r=>r[6]<=0||r[4]/1000>=r[6]||r[6]>=r[7]))throw Error("Invalid reported means");return ["dataset_id,gap_count,gap_mm,hpl_thickness_mm,strip_pitch_mm,estimated_threshold_fC,raw_voltage_threshold_mV,approx_mean_strip_charge_pC,streamer_exclusion_pC,HVeff_kV,efficiency_percent,reported_charge_uncertainty_pC",...rows.map(r=>[ "lee_et_al_2012-01",...r,"","",""].join(","))].join("\n")+"\n";}
const out=resolve(dirname(fileURLToPath(import.meta.url)),'../lee_et_al_2012/digitized/mid_plateau_mean_charge.csv');
mkdirSync(dirname(out),{recursive:true});writeFileSync(out,generate());
