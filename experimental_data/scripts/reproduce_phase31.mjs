import fs from 'node:fs'; import path from 'node:path'; import {fileURLToPath} from 'node:url';
const base=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const m=JSON.parse(fs.readFileSync(path.join(base,'phase31_manifest.json'),'utf8'));
function generate(tables){
 const out={},csv=(c,r)=>[c,...r].map(a=>a.map(v=>v==null?"":/[,"\n]/.test(String(v))?'"'+String(v).replaceAll('"','""')+'"':String(v)).join(",")).join("\n")+"\n";
 for(const t of tables){if(t.rows.some(r=>r.length!==t.columns.length||r.some(v=>typeof v==="number"&&!Number.isFinite(v))))throw Error("bad row "+t.path);out[t.path]=csv(t.columns,t.rows)}
 const a=tables.find(t=>t.id==="cardarelli_et_al_2013-01"),d=[];
 for(const r of a.rows){if(r[5]/1000!==r[9]||r[6]/1000!==r[10]||Math.abs(r[2]/100/r[1]-r[3])>1e-10)throw Error("unit conversion");d.push([r[0],r[2],r[5],r[6],Number((r[5]/r[6]).toFixed(8)),Number((r[5]/(2*r[6])).toFixed(8))])}
 out["cardarelli_et_al_2013/derived/table_3_charge_ratios.csv"]=csv(["front_end","voltage_V","total_fC","half_prompt_fC","ratio_total_to_half_prompt_means","ratio_total_to_inferred_full_prompt_means"],d);
 const c=tables.find(t=>t.id==="camarri_et_al_1998-01");for(const r of c.rows){if(!(r[2]<r[3]&&r[3]<r[4]&&r[4]<r[5])||Math.abs(r[5]/100/r[1]-r[6])>1e-10)throw Error("threshold integrity")}
 return out;
}
const out=generate(m.tables);const dest=process.argv[2]?path.resolve(process.argv[2]):base;
if(m.tables.filter(t=>t.count==='primary').reduce((n,t)=>n+t.rows.length,0)!==m.counts.new_primary_representation_rows)throw Error('count');
for(const [p,v] of Object.entries(out)){const f=path.join(dest,p);fs.mkdirSync(path.dirname(f),{recursive:true});fs.writeFileSync(f,v)}
console.log('Regenerated',Object.keys(out).length,'CSV files');
