# Regtest C-2D.inp of CP2K (graphene, hybrid functional with ADMM and k-points)

The energy and the stress of the regtest `QS/regtest-kp-hfx-admm/C-2D.inp` depended on the step at which the SCF stopped. All runs here use the CP2K master of 29 December 2026 (c9b3416ac9); only `CUTOFF` and `EPS_SCF` in the input differ.

![Deviation from the reference value and run time](graphene_regtest.png)

- `runs/cut<CUTOFF>_eps<EPS_SCF>_<MPI processes>x<threads>_<repetition>/`: input and output of every run. `cut120_eps1.0E-05` is the test before the change, `cut200_eps1.0E-06` after it.
- `runs/reg_2x2.log`, `runs/reg_1x2.log`: the regtest folder after the change (MPI processes x threads).
- `runs.txt`: one line per run: `CUTOFF`, `EPS_SCF`, MPI processes x threads, repetition, energy (Hartree), one third of the trace of the stress (bar), SCF steps, run time (s).
- `fig.py`: draws the figure (`python3 fig.py runs.txt /dev/null`). The point "A40 tester" is from the report of the CP2K dashboard.

With `CUTOFF 120`, the SCF does not converge in 128 steps for `EPS_SCF` 1E-7 and smaller (no energy in `runs.txt`). User names and paths in the outputs are replaced by placeholders.
