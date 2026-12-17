"""Ideal parallel-plate weighting diagnostics for stationary-ion 2D histories.

Independent of the electrostatic field solve; consumes states and integrated
fluxes, never advances physics. Positive sign is electron motion toward anode.
"""
import numpy as np
from scipy.constants import e


def planar_charge(mesh, initial, state, losses_e, electron_signal_e,
                  radial_weighted_loss_e):
    """All losses and signals are cumulative relative to ``initial``.

    Return signed electronic signal and independent moment identity, plus a
    conditional eventual-charge equivalent: remaining electrons and negative
    ions reach anode, remaining positive ions reach cathode, no more reactions
    or radial escape. This is not a calculated ion waveform or actual total
    signal for a dielectric detector. Side escape ends at its actual weighting
    coordinate. Initial neutral packets recover the generated-pair convention
    when boundary corrections vanish.
    """
    initial, state = np.asarray(initial), np.asarray(state)
    losses = np.asarray(losses_e, dtype=float)
    if (initial.shape != (3, mesh.nr, mesh.nz) or state.shape != initial.shape
            or not np.isfinite(initial).all() or not np.isfinite(state).all()
            or np.min(initial) < 0 or np.min(state) < 0
            or losses.shape != (3,) or not np.isfinite(losses).all()
            or np.min(losses) < 0
            or not np.isfinite([electron_signal_e, radial_weighted_loss_e]).all()
            or radial_weighted_loss_e < 0 or radial_weighted_loss_e > losses[2]*(1+1e-12)):
        raise ValueError('Invalid charge history')
    w = mesh.z[None, :]/mesh.gap_m
    S0 = mesh.integral(w*(initial[1]-initial[2]-initial[0]))
    S = mesh.integral(w*(state[1]-state[2]-state[0]))
    moment = S0-S+losses[1]+radial_weighted_loss_e
    # Future separation without reactions; no change to the simulated state.
    remaining = mesh.integral(w*state[1]+(1-w)*(state[0]+state[2]))
    eventual = electron_signal_e+remaining
    initial_net = mesh.integral(initial[1]-initial[2]-initial[0])
    # Independent charge-count formula for this same conditional projection.
    count_equiv = (S0 + mesh.integral(state[1])-initial_net-losses[0]
                   -losses[2]+radial_weighted_loss_e)
    return dict(Qe_C=e*electron_signal_e, Qe_moment_C=e*moment,
                Qtotal_eventual_C=e*eventual, Qtotal_count_C=e*count_equiv,
                Qe_over_Qtotal=electron_signal_e/eventual if eventual > 0 else None,
                moment_residual_e=electron_signal_e-moment,
                eventual_residual_e=eventual-count_equiv)
