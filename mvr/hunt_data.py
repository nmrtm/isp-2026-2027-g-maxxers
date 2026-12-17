# Legacy module, originally MVR_CODE/Open_SH_data.py (imports updated for the mvr/ package).
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mvr import trace_analysis as at
import glob
import peakutils

def OpenSHdataMatrix(data_path):
    data = pd.read_csv(data_path, skipinitialspace=True)

    # See the keys
    keys = data.keys()

    sweeps = []
    for s in range(1, len(keys) - 1):
        sweep_num = 'Sweep%s' % s
        sweep_repetition = data[sweep_num]
        sweeps.append(sweep_repetition.tolist())

    return sweeps

def OpenSHdata(data_path, VC = False):
    data = pd.read_csv(data_path, skipinitialspace=True)

    # See the keys
    keys = data.keys()
    #print (keys)

    # See content in 'star_name'
    time = data.Time_seconds

    # define some time parameters from your file
    dt = time[1]
    #print ('time step', dt, 's')
    fs = 1/time[1]
    #print ('sampling frequency', fs, 'Hz')
    total_time = len(time)*dt
    #print ('total time', total_time, 's')

    sweeps = []
    for s in range(1,len(keys)-1):
        sweep_num = 'Sweep%s' %s
        sweep_repetition = data[sweep_num]
        sweeps.append(sweep_repetition.tolist())

    trace = np.mean(sweeps, axis=0)
    if VC == True:
        n = -1.0
    else:
        n = 1.0
    # need to flip the trace because they point down
    trace_flip = trace*n

    # plt.figure()
    # for s in range(1,len(keys)-1):
    #    sweep_num = 'Sweep%s' %s
    #    sweep_repetition = data[[sweep_num]]
    #    sweep_rep_flip = sweep_repetition*n
    #    plt.plot(sweep_rep_flip, color='grey') #time[4000:]
    # #plt.plot(trace_flip, 'r')
    # plt.show()

    return dt, fs, total_time, trace_flip


def OpenSHdata_loop(data_path, filename, freq):
    path_to_file = data_path + filename
    file_path_list = glob.glob(path_to_file)
    #print (data_path)
    #print (file_path_list)

    for f in file_path_list:
        data = pd.read_csv(f, skipinitialspace=True)

        # See the keys
        keys = data.keys()

        # See content in 'star_name'
        time = data.Time_seconds
        sweep = data.Sweep10.tolist()
        #print (sweep)
        #print (time)

        sweeps = []
        for s in range(1,len(keys)-1):
            sweep_num = 'Sweep%s' %s
            sweep_repetition = data[sweep_num]
            sweeps.append(sweep_repetition.tolist())

        trace = np.mean(sweeps, axis=0)

        print ('generating figures')
        plt.figure()
        plt.title('%s, %s, nsweep = %s' %(f[-31:-4], freq, len(sweeps)))
        for s in range(1,len(keys)-1):
            sweep_num = 'Sweep%s' %s
            sweep_repetition = data[[sweep_num]]
            plt.plot(time, sweep_repetition, color='grey')
        plt.plot(time, trace, 'r')
        #plt.show()
        name = f[-31:-4]+'.png'
        #print (data_path)
        plt.savefig(data_path+'plots/'+name)
        #plt.show()


def CheckStimFile(dataStim_path, stim_freq, figure = True, figures_loop = False):
    data = pd.read_csv(dataStim_path, skipinitialspace=True)

    # See the keys
    keys = data.keys()
    #print (keys)

    # See content in 'star_name'
    time = data.Time_seconds

    # define some time parameters from your file
    dt = time[1]
    #print ('time step', dt, 's')
    fs = 1/time[1]
    #print ('sampling frequency', fs, 'Hz')
    total_time = len(time)*dt
    #print ('total time', total_time, 's')
    stim_jump = int((1/stim_freq)*fs)

    sweeps = []
    for s in range(1, len(keys) - 1):
        sweep_num = 'Sweep%s' % s
        sweep_repetition = data[sweep_num]
    sweeps.append(sweep_repetition.tolist())

    # find stimulation times using peakutils
    trace = np.mean(sweeps, axis=0)
    indexes = peakutils.indexes(trace, thres=0.5, min_dist=30)
    # we also store the maximum values in a list
    max_list = []
    for indx in indexes:
        m = max(trace[indx-100:indx+100])
        max_list.append(m)

    # it could happen that peakutils find more peaks that the ones related only with the stimulus
    # so we have to check the distance between indexes
    if len(indexes) > 8:
        print ('WARNING: found more peaks than number of stimulus')

    if figure == True:
        plt.figure()
        plt.title('mean stimulation trace \n %s' %indexes)
        plt.plot(trace)
        plt.plot(indexes, max_list, 'x')
        plt.show()

    if figures_loop == True:
        sweeps = []
        for s in range(1, len(keys) - 1):
            sweep_num = 'Sweep%s' % s
            sweep_repetition = data[sweep_num]
        sweeps.append(sweep_repetition.tolist())

        for s in range(1,len(keys)-1):
            plt.figure()
            sweep_num = 'Sweep%s' %s
            sweep_repetition = data[[sweep_num]]
            sweep_rep_flip = sweep_repetition
            plt.plot(time, sweep_rep_flip, color='grey')
        plt.show()

    return indexes
