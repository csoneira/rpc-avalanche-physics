"""Controlled positive multiplication laws; not measured RPC transport data."""
import numpy as np


def log_ratio(E, Eref, q, r):
    """Log(alpha(E)/alpha(Eref)); q is logarithmic sensitivity at Eref."""
    u = np.log(np.maximum(np.abs(E), 1.) / Eref)
    return q*u if r == 0 else q*np.expm1(r*u)/r


def slope(E, Eref, q, r):
    """d log(alpha)/dE, evaluated at positive nominal field (m/V)."""
    if np.any(np.asarray(E) <= 0):
        raise ValueError('Nominal field must be positive')
    return q/Eref*(np.asarray(E)/Eref)**(r-1)


def field_for_log_ratio(y, Eref, q, r):
    if q <= 0 or (r != 0 and 1+r*y/q <= 0):
        raise ValueError('Unreachable nominal multiplication coefficient')
    return float(Eref*np.exp(y/q if r == 0 else np.log1p(r*y/q)/r))


def coefficient(E, Eref, a_ref, q, r):
    return a_ref*np.exp(np.clip(log_ratio(E,Eref,q,r),-745,30))
