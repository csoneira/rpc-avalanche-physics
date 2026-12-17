"""Small resource-gate and early-dispatch controls.

No real OS limits are installed, and no scientific trajectory is run.
"""
import pytest
from axisymmetric_resource_guard import MIB, inspect_resources, reason_for_pause, resource_guard, read_memory_pressure
import run_axisymmetric_checkpoint_collection as driver


def healthy():
    return dict(available=4096*MIB,swap_total=2048*MIB,swap_free=1024*MIB,
                memory_max=512*MIB,memory_current=100*MIB,swap_max=0,
                disk_free=2000*MIB,psi_some=0.,psi_full=0.)


@pytest.mark.parametrize('change',[
    {'available':1535*MIB},{'swap_free':-1},{'memory_max':None},
    {'memory_max':513*MIB},{'swap_max':None},{'memory_current':384*MIB},
    {'disk_free':799*MIB},{'psi_some':1.0},{'psi_some':.2,'psi_full':.1},
    {'psi_some':float('nan')},{'psi_full':None},{'psi_some':.1,'psi_full':.2}])
def test_fail_closed_resource_thresholds(change):
    assert reason_for_pause(healthy()) is None
    assert reason_for_pause(dict(healthy(),**change))
    assert reason_for_pause(dict(healthy(),swap_total=0,swap_free=0)) is None


def test_read_actual_cgroup_contract_from_fixture(tmp_path):
    proc=tmp_path/'proc'; (proc/'self').mkdir(parents=True)
    (proc/'meminfo').write_text('MemAvailable: 3145728 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB\n')
    (proc/'pressure').mkdir()
    (proc/'pressure/memory').write_text('some avg10=0.05 avg60=0.0 avg300=0.0 total=1\nfull avg10=0.00 avg60=0.0 avg300=0.0 total=0\n')
    (proc/'self/cgroup').write_text('0::/scope\n')
    cg=tmp_path/'cgroup'; scope=cg/'scope'; scope.mkdir(parents=True)
    for k,v in [('memory.max',512*MIB),('memory.current',10*MIB),('memory.swap.max',0)]:
        (scope/k).write_text(str(v))
    r=inspect_resources(tmp_path,proc=proc,cgroup=cg)
    assert r['available']==3072*MIB and r['memory_max']==512*MIB
    assert r['psi_some']==.05 and r['psi_full']==0.
    (proc/'self/cgroup').write_text('0::/\n')
    with pytest.raises(ValueError,match='dedicated'):
        inspect_resources(tmp_path,proc=proc,cgroup=cg)


def test_driver_blocks_before_loading_historical_data(tmp_path,monkeypatch):
    hist=tmp_path/'old'; hist.mkdir()
    prefix=tmp_path/'prefix.json'; prefix.write_text('not a real budget')
    store=tmp_path/'store'; report=tmp_path/'new.json'
    monkeypatch.setattr(driver,'thread_guard',lambda:None)
    monkeypatch.setattr(driver,'resource_guard',lambda p:'test pressure')
    result=driver.dispatch('import',hist,prefix,store,report,0,evidence=tmp_path)
    assert result==dict(status='blocked',phase='import',reason='test pressure')
    assert not store.exists() and not report.exists()
    with pytest.raises(ValueError,match='segment count'):
        driver.dispatch('advance',hist,prefix,store,report,6,evidence=tmp_path)
    with pytest.raises(ValueError,match='segment count'):
        driver.dispatch('import',hist,prefix,store,report,1,evidence=tmp_path)
    with pytest.raises(ValueError,match='precede'):
        driver.dispatch('advance',hist,prefix,store,report,1,evidence=tmp_path)
    with pytest.raises(ValueError,match='distinct'):
        driver.dispatch('import',hist,prefix,hist,report,0,evidence=tmp_path)

def test_full_host_swap_is_advisory_only():
    r=dict(healthy(),available=1536*MIB,swap_free=0,psi_some=.99,psi_full=.09)
    assert reason_for_pause(r) is None
    assert reason_for_pause(dict(r,swap_max=1))
    assert reason_for_pause(dict(r,psi_some=1.))
    assert reason_for_pause(dict(r,available=1536*MIB-1))
    assert reason_for_pause(dict(r,memory_current=384*MIB))


@pytest.mark.parametrize('bad',[
    '',
    'some avg10=0.00\n',
    'some avg10=nan\nfull avg10=0.00\n',
    'some avg10=0.00 avg10=0.01\nfull avg10=0.00\n',
    'some avg10=0.00\nfull avg10=0.01\n'])
def test_invalid_psi_blocks(bad,tmp_path):
    p=tmp_path/'memory'
    p.write_text(bad)
    with pytest.raises(ValueError):
        read_memory_pressure(p)
