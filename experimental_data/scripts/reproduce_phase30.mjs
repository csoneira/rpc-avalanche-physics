import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const root=path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const m=JSON.parse(fs.readFileSync(path.join(root,'phase30_manifest.json'),'utf8'));
const cols=["dataset_id","series_id","source_locator","mode","gap_mm","voltage_kV","voltage_as_printed","voltage_kind","nominal_field_kV_cm","charge_pC","charge_as_printed","charge_statistic","relative_charge_width","charge_mean_uncertainty_pC","threshold_mV","efficiency_percent","r134a_percent","hfo_percent","co2_percent","isobutane_percent","sf6_percent","argon_percent","source_class","use","duplicate_group"];
const csv=(cols,rows)=>[cols,...rows].map(r=>r.map(v=>v==null?'':/[,"\n]/.test(String(v))?'"'+String(v).replaceAll('"','""')+'"':String(v)).join(',')).join('\n')+'\n';
const gas=['r134a_percent','hfo_percent','co2_percent','isobutane_percent','sf6_percent','argon_percent'];
const out={};
for(const r of m.records){if(r.gap_mm<=0||r.voltage_kV<=0||r.charge_pC<0||Math.abs(gas.reduce((s,k)=>s+r[k],0)-100)>1e-8)throw Error('invalid source row');const q={...r,nominal_field_kV_cm:Number((10*r.voltage_kV/r.gap_mm).toFixed(6)),charge_mean_uncertainty_pC:null};(out[r.paper_id]??=[]).push(cols.map(c=>q[c]));}
for(const [id,rows] of Object.entries(out)){const p=path.join(root,id,'digitized','printed_charge_summaries.csv');fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,csv(cols,rows));}
const eco=m.additional_context.ecogas_2024;for(const r of eco.gas_rows){if(Math.abs(r.slice(1).reduce((a,b)=>a+b,0)-100)>1e-8)throw Error('invalid ECOgas mixture');}
const p=path.join(root,'ecogas_2024','digitized','table_3_gas_compositions.csv');fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,csv(eco.gas_columns,eco.gas_rows));
if(m.records.length!==m.counts.new_primary_representation_rows)throw Error('count mismatch');
console.log('Reproduced',m.records.length,'charge summaries and',eco.gas_rows.length,'auxiliary mixture records');
