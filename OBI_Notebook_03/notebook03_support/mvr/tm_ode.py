# Legacy module, originally MVR_CODE/tmodesolve.py (imports updated for the mvr/ package).
# -*- coding: utf-8 -*-
"""
Tsodyks-Markram model solver (Maass and Markram 2002)
-> U_n decays to U_SE and the U_n*R_n and U_SE*(1-U_n) updates happen *after* the amplitude calculation
author: Andras Ecker, last update: 12.2018
"""


import numpy as np


def solve_TM(t_stims, USE, Trec, Tfac, ASE):
    """
    Solves the Tsodyks-Markram model and returns amplitudes corresponding to the input parameters
    :param t_stims: array of stim indicies (ms)
    :param USE: [0, 1] utilization of synaptic efficacy
    :param Trec: recovery time constanst (ms)
    :param Tfac: facilitation time constant (ms)
    :param ASE: absolute synaptic efficacy
    :return: Ampls: (normalized) amplitudes corresponding to input parameters
             tm_statevars: all TM state variables
    """
    
    #print('t_stims', t_stims)
    #print('U', USE)

    # Initialize state vectors
    U = np.zeros_like(t_stims)
    R = np.zeros_like(t_stims)
    Ampls = np.zeros_like(t_stims)
    R[0] = 1.0
    U[0] = USE
    Ampls[0] = ASE*U[0]*R[0]
    last_stim = t_stims[0]
    
    # solve TM equations
    for i in range(1, len(t_stims)):
        delta_t = t_stims[i] - last_stim
        #print('i', i)
        #print('t_stims[i]',t_stims[i])
        #print('delta_t=', delta_t)
        R[i] = 1.0 + (R[i-1] - 1.0 - R[i-1] * U[i-1]) * np.exp(-delta_t/Trec)
        U[i] = USE + (U[i-1] - USE + USE*(1.0-U[i-1])) * np.exp(-delta_t/Tfac)
        Ampls[i] = ASE*U[i]*R[i]
        last_stim = t_stims[i]

    tm_statevars = {"R": R, "U": U}

    return Ampls, tm_statevars
