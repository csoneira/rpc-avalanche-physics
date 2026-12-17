import sys
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'software'))
from workflow import ROOT,plan
from run_proposal import run_point
from analyze_proposal import diagnostics,fit_m3

def test_field_only():
    pts=plan(ROOT/'configs/proposals/field_dependence.json')['points']
    assert len(pts)==5
    assert len({p['physical']['E_V_m'] for p in pts})==5
    assert all(p['computational']==pts[0]['computational'] for p in pts)
    assert all({k:v for k,v in p['physical'].items() if k!='E_V_m'}=={k:v for k,v in pts[0]['physical'].items() if k!='E_V_m'} for p in pts)

def test_townsend_control(tmp_path):
    p=plan(ROOT/'configs/proposals/smoke.json')['points'][0];p['physical'].update(space=False,M=0)
    r=run_point(p,tmp_path/'point')
    with np.load(tmp_path/'point/result.npz',allow_pickle=False) as raw:
        d=diagnostics(raw,r)
        np.testing.assert_allclose(d.alpha_impact_over_alpha0.dropna(),1,rtol=1e-12)
        assert not d.precollection_valid.any()

def test_fit():
    n=np.geomspace(1e5,1e9,200);f=1/(1+(n/1e8)**1.2)
    d=pd.DataFrame(dict(N=n,t_ns=np.arange(len(n)),alpha_impact_over_alpha0=f,precollection_valid=True))
    r=fit_m3(d);assert abs(r['B']-1.2)<1e-8;assert abs(r['Ns']/1e8-1)<1e-8
