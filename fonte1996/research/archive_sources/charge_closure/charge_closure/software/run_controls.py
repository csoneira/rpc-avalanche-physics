"""Independent refinement and no-space-charge fixed experiments."""
from run_charge import run,ROOT
from concurrent.futures import ProcessPoolExecutor
import json
if __name__=='__main__':
 m=json.loads((ROOT/'manifest.json').read_text()); by={p['id']:p for p in m['points']};new=[]
 for id in ['E750000_d4_m150','E800000_d3_m150','E850000_d2.5_m150']:
  p=by[id];kw=p['simulation']|{'n':p['simulation']['n']*2};new.append({'id':id.replace('m150','m300'),'simulation':kw})
 for d in (2.,2.5,3.,6.):
  p=by[f'E800000_d{d:g}_m150'];new.append({'id':p['id']+'_noSC','simulation':p['simulation']|{'space':False}})
 m['points']+=new;(ROOT/'manifest.json').write_text(json.dumps(m,indent=2));
 with ProcessPoolExecutor(max_workers=4) as ex:
  for r in ex.map(run,new):
   m['executions'].append(r);(ROOT/'manifest.json').write_text(json.dumps(m,indent=2))
