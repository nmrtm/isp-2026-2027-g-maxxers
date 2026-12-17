# Legacy module, originally MVR_CODE/tmodesolve2.py (imports updated for the mvr/ package).
# -*- coding: utf-8 -*-
"""
Tsodyks-Markram model solver (Maass and Markram 2002)
-> U_n decays to U_SE and the U_n*R_n and U_SE*(1-U_n) updates happen *after* the amplitude calculation
author: Andras Ecker, last update: 12.2018
"""


import numpy as np

DELTA_T_ARRAY = [0., 100., 100., 100., 100., 100., 100., 500.]

def compute_fx(u_se, u_last, fac, x_last, dep, delta_t):
    u_spike = u_last * (1.0 - u_se) * np.exp(-delta_t/fac) + u_se #u_before(u_se, u_last, fac, delta_t)
    x_spike = 1.0 - ((1.0 - x_last) * np.exp(-delta_t/dep)) #x_before(x_last, dep, delta_t)
    #print ('u spike', u_spike)
    #print ('x spike', x_spike)
    spike_amp = u_spike * x_spike
    x_last = x_spike - x_spike * u_spike
    return spike_amp, u_spike, x_last

def spike_amplitudes(u_se, dep, fac):
    u_last = 0.0
    x_last = 1.0
    spike_array = []
    for delta_t in DELTA_T_ARRAY:
        spike_amp, u_last, x_last = compute_fx(u_se, u_last, fac, x_last, dep, delta_t)
        spike_array.append(spike_amp)
    return spike_array
