"""Reduced-law regression tests, no trajectory integration."""
import json
import numpy as np
import pytest
from analyze_axisymmetric_reduced import branch, errors, fit, load, predict, digest


@pytest.mark.parametrize('model,p', [('m3', [np.log(2e7), .73]),
                                   ('m3_b1', [np.log(2e7)]),
                                   ('exponential', [np.log(2e7)])])
def test_exact_recovery(model, p):
    n = np.geomspace(1e4, 6e6, 51)
    y = predict(model, n, p)
    r = fit(model, n, y)
    assert r['parameters'] == pytest.approx(p, rel=1e-7, abs=1e-7)
    assert r['training']['rmse'] < 1e-10
    assert not r['half_suppression_observed']
    assert r['half_population_outside_support']
    assert not r['at_parameter_bound']
    assert predict(model, r['N_half'], r['parameters']) == pytest.approx(.5)


def test_branch_stops_without_bridging():
    rows = [dict(t_ns=i, N=n, F_reaction=f, loss_over_net_reaction=l,
                 net_reaction_rate_s_inv=1.) for i,(n,f,l) in
            enumerate([(100,1.,0.), (200,1.01,0.), (300,.9,.01), (400,.8,0.)])]
    np.testing.assert_array_equal(branch(rows), [[0.,100.,1.],[1.,200.,1.01]])
    rows[2]['loss_over_net_reaction'] = 0.
    rows[2]['N'] = 200
    assert len(branch(rows)) == 2


def test_null_and_errors():
    n = np.geomspace(1e4, 6e6, 10)
    r = fit('null', n, np.ones_like(n))
    assert r['N_half'] is None and r['training']['rmse'] == 0.
    assert errors([], []) is None
    with pytest.raises(ValueError):
        fit('m3', n[::-1], np.ones_like(n))


def test_load_rejects_bad_checksum_and_contract(tmp_path):
    p = tmp_path/'input.json'
    p.write_text(json.dumps(dict(schema_version=1, data_kind='measured', case='x')))
    with pytest.raises(ValueError, match='checksum'):
        load(p, 'x', 'wrong')
    with pytest.raises(ValueError, match='contract'):
        load(p, 'x', digest(p.read_bytes()))
