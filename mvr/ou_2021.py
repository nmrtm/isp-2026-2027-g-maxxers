# Recovered on 2026-11-19 from MVR_CODE/__pycache__/ou.cpython-37.pyc (compiled 17 Feb 2021),
# the Python 3 version of ou.py that defined OU_generator (pure NumPy, no scipy.weave).
# The source file was later overwritten; this was decompiled with uncompyle6.

import numpy, numpy.random, time
time_it = False

def poisson_generator(rate, tsim):
    isi = numpy.random.exponential(1.0 / rate, int(tsim * 2.0 * rate))
    spikes = numpy.add.accumulate(isi)
    i = numpy.searchsorted(spikes, tsim)
    return numpy.resize(spikes, (i,))


def OU_generator_weave(dt, tau, sigma, y0, tsim):
    """ generates an OU process using forward euler
    dt = resolution
    tau = correlation time
    sigma = std dev of process
    y0 = mean/initial value
    tsim = how long to simulate
    """
    if time_it:
        t1 = time.time()
    t = numpy.arange(0, tsim, dt)
    y = numpy.zeros(numpy.shape(t), float)
    rng = numpy.random.normal(size=(numpy.shape(t)))
    y[0] = y0
    for i in range(1, len(t)):
        y[i] = y[i - 1] + dt / tau * (y0 - y[i - 1]) + numpy.sqrt(2 * dt / tau) * sigma * numpy.random.normal()

    if time_it:
        print("Elapsed ", time.time() - t1, " seconds.")
    return (y, t)


OU_generator = OU_generator_weave

