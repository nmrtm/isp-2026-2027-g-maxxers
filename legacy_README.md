# MVR code for the NeuroMatch project

Legacy Python code from **Barros-Zulaica et al. (2019), *Estimating the Readily-Releasable Vesicle Pool Size at Synaptic Connections in the Neocortex*, Front. Synaptic Neurosci.**, reorganised for the NeuroMatch Impact Scholars project on human vs mouse L2/3 PC→PC synapses.

The code is **outdated**: it was written for Python 2.7 / 3.7 and older package versions. Part of your work is to update it to a current Python version and current packages, and to adapt it to the Hunt et al. (2023) and Allen Synaptic Physiology (Campagnola et al., 2022) data.

Only the folder structure and the import lines were changed. The code itself is as it was, so results can be compared with the original analysis.

## Folder structure

```
MVR_CODE_NeuroMatch/
├── mvr/                     Python package with the reusable functions
├── notebooks/               Notebooks, numbered in the order of the analysis
│   └── older_versions/      Earlier versions of the same analyses (reference only)
├── scripts_reference/       Old scripts for the noise and Nrrp steps (reference only)
├── mechanisms/              NEURON .mod files (Tsodyks–Markram synapse)
├── data/                    Data read by the notebooks (see below)
├── requirements_legacy.txt  Packages the old code used
└── README.md
```

## The `mvr` package

| Module | Old file | What it does |
|---|---|---|
| `trace_analysis` | `AnalyzeTrace.py` | Core analysis: τmem fit on the recovery EPSP (`compute_TauMem`), deconvolution (`deconvolver`), EPSP peaks and amplitudes (`compute_peaks`, `compute_amplitude`, `amp_rise_lat_firstEPSP`), normalisation, failures, CV (`cv_deconv`, `cv_JKK` = jackknife), and the TM amplitudes/fitness used by the genetic algorithm |
| `hunt_data` | `Open_SH_data.py` | Loading the Hunt et al. recordings (CSV/ABF exports) and checking stimulus files |
| `tm_fit_ga` | `UDF_GeneticAlgorithm.py` | Tsodyks–Markram (U, D, F) fit with a genetic algorithm (DEAP), as in the 2019 paper |
| `tm_recursive` | `tmodesolve2.py` | TM model, recursive equations (used by `tm_evaluator`) |
| `tm_ode` | `tmodesolve.py` | TM model, ODE solution (used by `tm_evaluator_onefreq`) |
| `tm_evaluator` | `tmevaluator.py` | BluePyOpt evaluator for the TM fit |
| `tm_evaluator_onefreq` | `tmevaluator_Onefreq.py` | BluePyOpt evaluator for the TM fit, one stimulation frequency |
| `ou` | `ou.py` | Ornstein–Uhlenbeck noise generators (needs `scipy.weave`) |
| `ou_2021` | recovered `ou.py` (Feb 2021) | Pure-NumPy OU generator, `OU_generator(dt, tau, sigma, y0, tsim)` |
| `autocorr` | `corr.py` | Autocorrelation functions (used by `ou_fit`) |
| `ou_fit` | `ou_tester.py` | Fit of OU noise parameters (σ, τ) to recorded traces |
| `ks2d` | `ndtest.py` | Two-dimensional Kolmogorov–Smirnov test |

To keep the old code working, the notebooks import modules under their old names, for example `from mvr import trace_analysis as at`. Each notebook starts with a cell that adds the project folder to the Python path.

## Notebooks, in the order of the analysis

| Notebook | Step |
|---|---|
| `01_trace_analysis_basics` | Walk-through of `trace_analysis` on the rat L5 example data: averaging, τmem, deconvolution, peaks, CV |
| `02_noise_OU_parameters` | Extract OU noise parameters from in vitro traces |
| `03_TM_model_fitting` | Fit the TM model (U, D, F) |
| `04_Hunt_human_synapses_analysis` | Full analysis of the Hunt et al. human recordings (2 mM Ca²⁺) |
| `05_Allen_TM_fitting` | TM fit of the Allen Synaptic Physiology data (from CSV files exported from the database) |
| `06_Allen_results_tables` | Tables of the Allen fit results per connection type |
| `07_TM_parameter_distributions` | Plots of the U, D, F distributions |
| `08_NRRP_from_CV` | Estimate Nrrp by comparing simulated and experimental CV |

`older_versions/` holds earlier notebooks (2020) with the same steps. They are kept for reference only.

## How this maps to the project

| Project step | Where to look |
|---|---|
| Load the data | `hunt_data`, notebook 04 (Hunt); notebook 05 (Allen, will need `aisynphys`) |
| EPSP amplitudes from raw sweeps | `trace_analysis`, notebooks 01 and 04 |
| CV profiles (jackknife) | `trace_analysis.cv_JKK`, notebook 01 |
| OU noise | `ou_fit`, notebook 02, `scripts_reference/Calibrate_noise.py` |
| TM fit with a genetic algorithm | `tm_fit_ga`, notebooks 03–05 |
| Nrrp from CV matching | notebook 08, `scripts_reference/NRRP_CV_1.py`, `NRRP_CV_generalization.py` |
| 2D KS test | `ks2d` |

## Data

| Folder | What it is | Used by |
|---|---|---|
| `data/rat_L5_TTPC_2019/invitro_raw.h5.zip` | Rat L5 TTPC paired recordings used in Barros-Zulaica et al. 2019. **Unzip it first.** Use it to check that the updated code gives the same results as before | notebooks 01, 02; `scripts_reference` |
| `data/Hunt_2023/BbpConnectionDataShare200501/human/` | Hunt et al. human L2/3 PC→PC paired recordings (.abf), as shared by the VU Amsterdam group in May 2020 | notebook 04 |
| `data/Hunt_2023/csvFiles2018_Connections_Ca2/` | Hunt et al. connections at 2 mM Ca²⁺ exported as CSV (stimulus and response files) | notebook 04 |
| `data/Allen_Campagnola_2022/PSP_values_DBmedium_final.csv` | PSP amplitudes per connection, extracted from the Allen Synaptic Physiology database ('medium' version) | notebooks 05, 06 |
| `data/Allen_Campagnola_2022/UDF_values_DBmedium_final_01_original*.csv` | Results of the TM fit of those connections (output of notebook 05) | notebook 06 |
| `data/Allen_Campagnola_2022/human_cell_types_specimen_details.csv` | Metadata of the human specimens (Allen) | reference |

**The Hunt et al. data are not public.** They are shared for this project only; do not redistribute them.

Not included:
- **The Allen database itself** (over 80 GB). Download what you need with the `aisynphys` package.
- **`tablesPerConnection/`**: notebook 06 writes these tables itself.
- **Simulation outputs** (`noise_sim_*.h5`, `noisy_simulations*/`) read by notebook 08 and the Nrrp scripts. They came from the BBP cluster and are not available any more; in this project they will be replaced by your own paired-neuron simulations on the OBI platform.

## Known problems to fix

Found while reorganising (tested with Python 3.10):

1. **`scipy.weave` no longer exists.** `mvr/ou.py`, `mvr/autocorr.py` and `mvr/ou_fit.py` fail to import. Rewrite the OU generator and autocorrelation with NumPy (or Numba).
2. **`OU_generator`** was missing from `ou.py`. The Python 3 version that defined it (pure NumPy) was recovered from an old compiled file and is now `mvr/ou_2021.py`; `scripts_reference/add_noise_to_inSilicoh5.py` imports it from there. It can serve as the starting point for fixing item 1.
3. **`matplotlib.use('TkAgg')`** at the top of `mvr/trace_analysis.py` forces a desktop GUI backend. Where there is none (e.g. a JupyterHub), anything that then imports `matplotlib.pyplot`, such as `hunt_data`, fails. Remove that line.
4. **Hard-coded paths** to the original computer (`/Users/natalibarros/...`) in most notebooks and scripts. The input paths now point to `data/` (see the Data section); output paths (figures, text files) still need to be changed.
5. **`tm_fit_ga` relies on a module-level global** (`EXPERIMENTAL`) and creates DEAP classes on import. Wrap it in a function that takes the data as an argument.
6. **Several TM implementations** (`tm_recursive`, `tm_ode`, and `compute_fitness` in `trace_analysis`). Check they agree, then keep one.
7. `trace_analysis.savitzky_golay` can be replaced by `scipy.signal.savgol_filter`.
8. The Allen notebooks read CSV files exported from an old database version; the new analysis should load the data with `aisynphys`.

The modules not listed above import correctly with current versions of NumPy, SciPy, DEAP and BluePyOpt, but their results still need to be checked against the original outputs (most notebooks keep their saved outputs for this).

## Not included

Code in the original folder that is not needed here: the CMA optimisation code, John Ramon's original scripts (`JohnRanonCode_raw`, `MESSI CODE`; `tm_fit_ga` is a copy of them), one-off test scripts, compiled files (`.pyc`, `x86_64/`) and IDE settings.
