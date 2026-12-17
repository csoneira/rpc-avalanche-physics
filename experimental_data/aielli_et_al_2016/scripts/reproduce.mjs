import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const m=JSON.parse(fs.readFileSync(path.join(root,'phase32_manifest.json'),'utf8'));
const f=x=>Number(x.toFixed(8));
const rows=m.source_rows.flatMap(([g,e,v0,q0,v1,q1,p,a,b])=>[[g,e,'unamplified',v0,f(v0/(100*g)),q0,'','','','journal_table3'],[g,e,'amplified',v1,f(v1/(100*g)),q1,p,a,b,'journal_tables2_3']]);
if(rows.length!==6||new Set(rows.map(r=>r.slice(0,4).join(','))).size!==6||rows.some(r=>r[5]<=0)||m.source_rows.some(r=>r[2]<=r[4]))throw Error('row check failed');
const csv="gap_mm,efficiency_percent,readout,voltage_V,nominal_field_kV_cm,mean_prompt_plus_ionic_pC,table2_input_prompt_pC,table2_input_amplitude_mV,table2_output_amplitude_mV,source_locator\n"+rows.map(r=>r.join(',')).join('\n')+'\n';
const ratios='gap_mm,efficiency_percent,voltage_unamplified_V,voltage_amplified_V,voltage_reduction_V,mean_total_unamplified_over_amplified,mean_total_over_reported_input_prompt_amplified\n'+m.source_rows.map(([g,e,v0,q0,v1,q1,p])=>[g,e,v0,v1,v0-v1,f(q0/q1),f(q1/p)].join(',')).join('\n')+'\n';
for(const [p,s] of [['aielli_et_al_2016/digitized/working_points.csv',csv],['aielli_et_al_2016/derived/working_point_ratios.csv',ratios]]){if(fs.readFileSync(path.join(root,p),'utf8')!==s)throw Error('Mismatch: '+p);}
console.log('Phase 32 tables reproduce exactly');
