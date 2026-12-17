"""Local-field transport for the cylindrical model of Paulo Fonte (1996).
Independent extension; DOI 10.1109/23.502307. SI units throughout.
"""
import numpy as np
from scipy.interpolate import PchipInterpolator

COLUMNS = ('E_V_m', 'flux_speed_m_s', 'D_L_m2_s', 'ionization_s_inv', 'attachment_s_inv')


class TransportTable:
    """Fixed mixture, pressure and temperature; temporal rates, flux transport.

    No extrapolation, no silent pressure scaling, no conversion of SST alpha.
    """
    def __init__(self, values, metadata):
        a = np.asarray(values, dtype=float)
        if a.ndim != 2 or a.shape[1] != len(COLUMNS) or len(a) < 3:
            raise ValueError('Need at least three rows with the five SI columns')
        if not np.isfinite(a).all() or np.any(a < 0) or np.any(np.diff(a[:, 0]) <= 0):
            raise ValueError('Nonfinite, negative or unordered transport data')
        if metadata.get('convention') != 'flux_temporal' or metadata.get('B_T') != 0:
            raise ValueError('Only zero-B flux transport and temporal rates supported')
        for key in ('source', 'mixture', 'pressure_Pa', 'temperature_K', 'data_kind'):
            if key not in metadata or not metadata[key]:
                raise ValueError('Missing provenance: ' + key)
        for key in ('pressure_Pa', 'temperature_K'):
            if not np.isfinite(metadata[key]) or metadata[key] <= 0:
                raise ValueError('Invalid thermodynamic state')
        if metadata['data_kind'] not in ('swarm_calculation', 'measurement', 'synthetic_test'):
            raise ValueError('Unknown data kind')
        if a[0, 0] == 0 and a[0, 1] != 0:
            raise ValueError('Nonzero zero-field drift speed')
        self.metadata = dict(metadata)
        self.values = a.copy()
        self.lo, self.hi = a[0, 0], a[-1, 0]
        self.interpolator = PchipInterpolator(a[:, 0], a[:, 1:], axis=0, extrapolate=False)

    def evaluate(self, field):
        E = np.asarray(field, dtype=float)
        if not np.isfinite(E).all() or np.any(abs(E) < self.lo) or np.any(abs(E) > self.hi):
            raise ValueError('Field outside validated transport-table support')
        v, D, ion, attach = np.moveaxis(self.interpolator(abs(E)), -1, 0)
        return np.sign(E)*v, D, ion, attach

    def net_per_drift_length(self, field):
        v, _, ion, attach = self.evaluate(field)
        if np.any(v == 0):
            raise ValueError('Undefined coefficient at zero drift speed')
        return (ion-attach)/abs(v)
