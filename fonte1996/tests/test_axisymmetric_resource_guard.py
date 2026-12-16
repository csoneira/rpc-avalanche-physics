"""Hosted-only resource-gate and early-dispatch controls.

No real OS limits are installed, and no scientific trajectory is run.
"""
import pytest
from axisymmetric_resource_guard import MIB, inspect_resources, reason_for_pause, resource_guard
import run_axisymmetric_checkpoint_collection as driver


def healthy():
    return dict(available=4096*MIB,swap_total=2048*MIB,swap_free=1024*MIB,
                memory_max=512*MIB,memory_current=100*MIB,swap_max=0,
                disk_free=2000*MIB)


@pytest.mark.parametrize('change',[
    {'available':2047*MIB},{'swap_free':255*MIB},{'memory_max':None},
    {'memory_max':513*MIB},{'swap_max':None},{'memory_current':384*MIB},
    {'disk_free':799*MIB}])
def test_fail_closed_resource_thresholds(change):
    assert reason_for_pause(healthy()) is None
    assert reason_for_pause(dict(healthy(),**change))
    assert reason_for_pause(dict(healthy(),swap_total=0,swap_free=0)) is None


def test_read_actual_cgroup_contract_from_fixture(tmp_path):
    proc=tmp_path/'proc'; (proc/'self').mkdir(parents=True)
    (proc/'meminfo').write_text('MemAvailable: 3145728 kB\nSwapTotal: 0 kB\nSwapFree: 0 kB\n')
    (proc/'self/cgroup').write_text('0::/scope\n')
    cg=tmp_path/'cgroup'; scope=cg/'scope'; scope.mkdir(parents=True)
    for k,v in [('memory.max',512*MIB),('memory.current',10*MIB),('memory.swap.max',0)]:
        (scope/k).write_text(str(v))
    r=inspect_resources(tmp_path,proc=proc,cgroup=cg)
    assert r['available']==3072*MIB and r['memory_max']==512*MIB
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
