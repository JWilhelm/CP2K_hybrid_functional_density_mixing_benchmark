# Density mixing with hybrid functionals and ADMM in CP2K

Benchmark of the pull request "Mix the density matrix also for ADMM with density mixing and hybrid functionals".

ADMM computes the Hartree-Fock exchange in a small auxiliary basis from an auxiliary density matrix P_aux. With `ADMM_PURIFICATION_METHOD NONE` (also set by `ADMM_TYPE ADMM2`, `ADMMP`, `ADMMQ` and `ADMMS`), the current CP2K master computes P_aux from the orbitals of the last SCF step. With the pull request, the density matrix P is mixed together with the electron density, and P_aux = A P Aᵀ is computed from the mixed P.

![SCF convergence](scf_convergence.png)

HSE06 with ADMM (`NONE`) and RI-RS Hartree-Fock exchange, `METHOD BROYDEN_MIXING`, `BETA 0.5`, `EPS_SCF 1.0E-7`, atomic guess. Every run used 4 MPI ranks with 8 threads each on nodes with 128 cores. "no (1E-3)" means: not converged in the allowed number of SCF steps, with the largest change of the density matrix in the last step in brackets. Energies in Hartree, run times in seconds, memory per MPI process in GiB.

## Crystals, slabs and layers with k-points, at most 200 SCF steps

Graphene, MoS₂ and the Fe slab are layers with vacuum in between; the cell is periodic in x, y and z, with k-points only in x and y.

The 12 systems and the four values of `ALPHA` were fixed before the final runs; all 48 runs are listed. 34 converge with the current CP2K master and 37 with the pull request. The eight systems that always converge (Cr, Si, graphene, Al, MgO, MoS₂, Pt, TiO₂) need 1108 steps in total with the current CP2K master and 1031 with the pull request. Their total run time grows from 1866 to 2041 s (9 %). Averaged over the four runs of each system, the time per SCF step grows by 7 % (MoS₂) to 24 % (Cr), and the memory by up to 10 % (Ni). The time per step is taken from the timing table at the end of the output (`scf_env_do_scf_inner_loop` without `setup_hfx_ri_rs_kp`, divided by the number of steps). The low memory of TiO₂ with `ALPHA 0.3` and the current CP2K master (1.76 GiB) is an outlier; the other three runs use 2.17 to 2.21 GiB. With `ALPHA 0.1`, Cr and Pt need about 50 % more steps.

The number of steps is not exactly reproducible: rounding errors change the end of a slowly converging SCF. For MoS₂ with `ALPHA 0.1`, a second run of the pull request took 110 instead of 95 steps, with the same energy (`repeated_runs`).

| System, k-points | `ALPHA` | SCF steps, master | SCF steps, pull request | Energy, master | Energy, pull request | Run time, master | Run time, pull request | Memory, master | Memory, pull request |
|---|---|---|---|---|---|---|---|---|---|
| NiO, `4x4x4` | 0.1 | 99 | 90 | -370.487797 | -370.487796 | 896 | 897 | 3.44 | 3.48 |
| NiO, `4x4x4` | 0.2 | 86 | 59 | -370.487796 | -370.487796 | 751 | 633 | 3.45 | 3.49 |
| NiO, `4x4x4` | 0.3 | no (5E-2) | 57 | -370.705960 | -370.487796 | 1469 | 634 | 3.46 | 3.49 |
| NiO, `4x4x4` | 0.4 | no (4E-1) | 42 | -370.679028 | -370.487796 | 1372 | 580 | 3.47 | 3.48 |
| FeO, `4x4x4` | 0.1 | no (2E+0) | no (2E-5) | -276.198896 | -279.095622 | 905 | 977 | 2.57 | 2.62 |
| FeO, `4x4x4` | 0.2 | no (4E-3) | no (7E-7) | -279.095640 | -279.095622 | 800 | 879 | 2.58 | 2.60 |
| FeO, `4x4x4` | 0.3 | no (2E-1) | no (2E-7) | -276.938698 | -279.095622 | 886 | 977 | 2.57 | 2.61 |
| FeO, `4x4x4` | 0.4 | no (1E-3) | 142 | -279.095492 | -279.095622 | 802 | 653 | 2.57 | 2.61 |
| Fe slab, `8×8` | 0.1 | no (6E-1) | no (5E-6) | -613.809401 | -617.329265 | 416 | 476 | 2.71 | 2.91 |
| Fe slab, `8×8` | 0.2 | no (8E-2) | no (1E-6) | -617.049639 | -617.329276 | 411 | 464 | 2.77 | 2.92 |
| Fe slab, `8×8` | 0.3 | no (1E-1) | no (6E-3) | -618.537467 | -617.329366 | 406 | 465 | 2.77 | 2.91 |
| Fe slab, `8×8` | 0.4 | no (1E+0) | no (6E-3) | -616.470768 | -617.327988 | 409 | 464 | 2.80 | 2.93 |
| Ni, `8x8x8` | 0.1 | no (1E-6) | no (1E-3) | -169.182315 | -169.182225 | 1860 | 2038 | 3.31 | 3.65 |
| Ni, `8x8x8` | 0.2 | no (3E-6) | no (1E-3) | -169.182310 | -169.182197 | 1835 | 2058 | 3.32 | 3.66 |
| Ni, `8x8x8` | 0.3 | no (1E-6) | no (3E-3) | -169.182308 | -169.182459 | 1850 | 2040 | 3.32 | 3.65 |
| Ni, `8x8x8` | 0.4 | no (2E-6) | no (1E-3) | -169.182310 | -169.182260 | 1830 | 2061 | 3.33 | 3.64 |
| Cr, `8x8x8` | 0.1 | 43 | 67 | -86.720579 | -86.720578 | 131 | 200 | 1.83 | 1.94 |
| Cr, `8x8x8` | 0.2 | 37 | 36 | -86.720578 | -86.720578 | 121 | 138 | 1.84 | 1.94 |
| Cr, `8x8x8` | 0.3 | 34 | 32 | -86.720577 | -86.720578 | 116 | 128 | 1.84 | 1.94 |
| Cr, `8x8x8` | 0.4 | 30 | 24 | -86.720578 | -86.720578 | 109 | 112 | 1.83 | 1.93 |
| Si, `6x6x6` | 0.1 | 39 | 27 | -7.874246 | -7.874246 | 36 | 29 | 0.77 | 0.77 |
| Si, `6x6x6` | 0.2 | 27 | 17 | -7.874246 | -7.874246 | 26 | 20 | 0.75 | 0.77 |
| Si, `6x6x6` | 0.3 | 21 | 16 | -7.874246 | -7.874246 | 22 | 19 | 0.75 | 0.77 |
| Si, `6x6x6` | 0.4 | 16 | 13 | -7.874246 | -7.874246 | 17 | 16 | 0.74 | 0.77 |
| Graphene, `12×12` | 0.1 | 63 | 48 | -11.381507 | -11.381508 | 16 | 13 | 0.60 | 0.61 |
| Graphene, `12×12` | 0.2 | 51 | 47 | -11.381508 | -11.381508 | 13 | 13 | 0.60 | 0.61 |
| Graphene, `12×12` | 0.3 | 44 | 31 | -11.381508 | -11.381507 | 11 | 9 | 0.60 | 0.61 |
| Graphene, `12×12` | 0.4 | 39 | 29 | -11.381508 | -11.381508 | 10 | 9 | 0.60 | 0.61 |
| Al, `8x8x8` | 0.1 | 17 | 20 | -2.071709 | -2.071708 | 32 | 39 | 1.00 | 1.08 |
| Al, `8x8x8` | 0.2 | 16 | 16 | -2.071709 | -2.071708 | 31 | 33 | 1.00 | 1.08 |
| Al, `8x8x8` | 0.3 | 13 | 14 | -2.071708 | -2.071708 | 27 | 30 | 1.00 | 1.08 |
| Al, `8x8x8` | 0.4 | 14 | 14 | -2.071708 | -2.071708 | 28 | 30 | 0.99 | 1.08 |
| MgO, `6x6x6` | 0.1 | 33 | 27 | -79.443429 | -79.443429 | 40 | 39 | 0.88 | 0.87 |
| MgO, `6x6x6` | 0.2 | 26 | 22 | -79.443428 | -79.443429 | 35 | 34 | 0.87 | 0.88 |
| MgO, `6x6x6` | 0.3 | 20 | 17 | -79.443429 | -79.443429 | 30 | 29 | 0.84 | 0.88 |
| MgO, `6x6x6` | 0.4 | 19 | 16 | -79.443429 | -79.443429 | 29 | 28 | 0.83 | 0.89 |
| MoS₂ monolayer, `6×6` | 0.1 | 87 | 95 | -88.715133 | -88.715132 | 47 | 54 | 0.91 | 0.92 |
| MoS₂ monolayer, `6×6` | 0.2 | 64 | 60 | -88.715133 | -88.715133 | 37 | 37 | 0.91 | 0.92 |
| MoS₂ monolayer, `6×6` | 0.3 | 54 | 51 | -88.715132 | -88.715131 | 33 | 33 | 0.89 | 0.92 |
| MoS₂ monolayer, `6×6` | 0.4 | 46 | 41 | -88.715131 | -88.715132 | 29 | 28 | 0.90 | 0.93 |
| Pt, `8x8x8` | 0.1 | 40 | 58 | -120.151396 | -120.151395 | 82 | 124 | 1.46 | 1.56 |
| Pt, `8x8x8` | 0.2 | 33 | 37 | -120.151396 | -120.151395 | 74 | 91 | 1.46 | 1.56 |
| Pt, `8x8x8` | 0.3 | 23 | 25 | -120.151395 | -120.151396 | 62 | 71 | 1.46 | 1.56 |
| Pt, `8x8x8` | 0.4 | 25 | 22 | -120.151396 | -120.151396 | 64 | 67 | 1.46 | 1.56 |
| TiO₂ (rutile), `4x4x6` | 0.1 | 47 | 38 | -180.780266 | -180.780266 | 156 | 164 | 2.21 | 2.30 |
| TiO₂ (rutile), `4x4x6` | 0.2 | 31 | 30 | -180.780266 | -180.780266 | 137 | 143 | 2.17 | 2.30 |
| TiO₂ (rutile), `4x4x6` | 0.3 | 30 | 21 | -180.780266 | -180.780266 | 135 | 132 | 1.76 | 2.27 |
| TiO₂ (rutile), `4x4x6` | 0.4 | 26 | 20 | -180.780266 | -180.780266 | 131 | 129 | 2.21 | 2.30 |

Ni gets worse with the pull request. Ni has several SCF solutions with nearly the same energy. Without ADMM, it has behaved in the same way since cp2k/cp2k#7475 (`Ni_without_ADMM`): no run converges in 200 steps, and the energy is 53 meV higher than before that pull request.

| `ALPHA` | Largest change of the density matrix after 200 steps, before #7475 | with #7475 (current CP2K master) | Energy, before #7475 | Energy, with #7475 |
|---|---|---|---|---|
| 0.3 | 1E-6 | 5E-4 | -169.181819 | -169.179869 |
| 0.4 | 2E-7 | 4E-6 | -169.181819 | -169.179866 |

## Copper sites at the Γ point, `ALPHA 0.2`, at most 100 SCF steps

`ADMM_PURIFICATION_METHOD NONE_DM` already mixes the density matrix in the current CP2K master. It is available only without k-points.

| System | SCF steps, master | SCF steps, pull request | SCF steps, master with `NONE_DM` | Energy, master | Energy, pull request | Energy, master with `NONE_DM` | Run time, master | Run time, pull request | Memory, master | Memory, pull request |
|---|---|---|---|---|---|---|---|---|---|---|
| Azurin, Cu(II) site, 39 atoms | no (4E-4) | 67 | 68 | -183.397222 | -183.391638 | -183.391639 | 5916 (SCF steps only) | 4126 | not printed | 25.05 |
| Stellacyanin, Cu(II) site, 39 atoms | no (6E-6) | 68 | 79 | -198.588927 | -198.588870 | -198.588867 | 5614 (SCF steps only) | 4171 | not printed | 25.02 |
| Multicopper oxidase, Cu(II) site, 39 atoms | no (2E-6) | 62 | 62 | -183.409842 | -183.409844 | -183.409846 | 5938 (SCF steps only) | 3768 | not printed | 25.02 |
| [CuCl₄]²⁻ | 57 | 61 | not calculated | -108.417785 | -108.417785 | | 3385 | 3712 | 24.78 | 24.79 |
| [Cu(NH₃)₄]²⁺ | 58 | 55 | not calculated | -94.728395 | -94.728394 | | 3231 | 2913 | 24.85 | 24.84 |

A run stops when the SCF does not converge in 100 steps, before the total run time and the memory are printed. For comparison, the SCF steps of the pull request take 4104 s (azurin), 4150 s (stellacyanin) and 3747 s (multicopper oxidase).

## Changed reference values of regtests

Eight reference values of six regtests change, because these tests stop after 5 SCF steps (ACE) or have a loose `EPS_SCF`. The same inputs with tight thresholds (`EPS_SCF 1.0E-8` for ACE, `1.0E-9` for Si and Li; `REBUILD_FREQUENCY 1` for ACE, because with 20 the SCF can stop with an outdated exchange operator) give the same energies (`tight_thresholds`):

| System | SCF steps, master | SCF steps, pull request | Energy, master (Hartree) | Energy, pull request (Hartree) | Difference (µeV) |
|---|---|---|---|---|---|
| H₂O, ACE, ADMMS, Broyden | 23 | 20 | -17.179724004 | -17.179724004 | 0.00 |
| H₂O, ACE, ADMMS, Kerker | 46 | 53 | -17.179724004 | -17.179724004 | 0.00 |
| Si, RI-RS, ADMMP, `3x3x3` | 24 | 19 | -7.869517388 | -7.869517388 | 0.00 |
| Si, RI-RS, ADMMS, `3x3x3` | 24 | 19 | -7.869612071 | -7.869612071 | 0.00 |
| Si, RI-RS, ADMM2, unrestricted | 26 | 18 | -7.858201829 | -7.858201829 | 0.01 |
| the same with `EPS_DEFAULT 1.0E-12` | 26 | 18 | -7.858061766 | -7.858061766 | 0.00 |
| Li, GAPW, unrestricted | 18 | 20 | -14.996649109 | -14.996649109 | 0.00 |
| H₂O, `&XAS` (transition potential) | 28 | 28 | -66.621706721 | -66.621706721 | 0.00 |

For `&XAS`, the energy is the one of the SCF with half a core hole (GAPW, `EPS_SCF 1.0E-6`); this SCF is not changed by the pull request.

`forces_finite_differences` compares the forces with finite differences of the energy for H₂O at the Γ point and Si with `3x3x3` k-points; the largest difference is 7E-7 Hartree/Bohr.

Run time of the regtests, slowest of ten runs with 2 MPI ranks and 2 threads each:

| Regtest | SCF steps, master | SCF steps, pull request | Run time (s), master | Run time (s), pull request |
|---|---|---|---|---|
| `H2O-ADMM2-BROYDEN.inp` (new) | 18 | 13 | 2.8 | 2.1 |
| `h2o-admm-ace-gpw-broyden.inp` | 5 | 5 | 1.1 | 1.0 |
| `h2o-admm-ace-gpw-kerker.inp` | 5 | 5 | 1.0 | 1.2 |
| `Li-gapw-uks.inp` | 11 | 12 | 5.3 | 5.4 |
| `01_RIRS_PBE0_Si_ADMMP_forces_stress.inp` | 14 | 10 | 4.7 | 3.5 |
| `02_RIRS_PBE0_Si_ADMMS_forces_stress.inp` | 14 | 10 | 4.9 | 3.9 |
| `03_RIRS_HSE06_Si_ADMM2_UKS_energy.inp` | 16 | 10 | 4.5 | 3.0 |

## Versions

- Crystals: current CP2K master 302ae76d11, and the pull request on top of it.
- Copper sites: the pull request on top of 19fea699d5; `master` is 9db05bb9ed for the three proteins, just before cp2k/cp2k#7475 was merged (that pull request does not change ADMM with `NONE`), and 19fea699d5 for [CuCl₄]²⁻ and [Cu(NH₃)₄]²⁺; `master_NONE_DM` is 9db05bb9ed.
- `Ni_without_ADMM`: 9db05bb9ed before #7475 and 19fea699d5 with it.
- After these runs, the variable that tells ADMM to use the mixed P was moved to another derived type, without a change of the method. The crystals Si, graphene, Al, MgO and MoS₂ were repeated with this final code (`repeated_runs`, inputs as in `<system>/alpha_<ALPHA>/pull_request`): same energies within 2E-6 Hartree. `tight_thresholds` and `forces_finite_differences` also use the final code. The copper sites were not repeated.

## Files

`<system>/alpha_<ALPHA>/{master,pull_request}` and `<copper site>/{master,pull_request,master_NONE_DM}` hold input and output of every run; `repeated_runs`, `tight_thresholds` and `forces_finite_differences` are explained above. Paths and user names in the outputs are replaced by placeholders. `scf_convergence_plot.py` draws the figure.
