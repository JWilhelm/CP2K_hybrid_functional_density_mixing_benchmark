# Density mixing with hybrid functionals in CP2K

The follow-up benchmark with ADMM (auxiliary density matrix method) is in the folder [`with_admm`](with_admm).

Benchmark of the pull request "Mix the density matrix together with the density for hybrid functionals".

Broyden, Pulay and multisecant mixing mix the electron density on the grid. Hartree-Fock exchange is computed from the density matrix, which the current CP2K master does not mix. With the pull request, both are mixed with the same coefficients.

![SCF convergence](scf_convergence.png)

## All test cases

HSE06 with RI-RS Hartree-Fock exchange, `METHOD BROYDEN_MIXING`, `ALPHA 0.2`, `BETA 0.5`, `EPS_SCF 1.0E-7`. Every run used 4 MPI ranks with 8 threads each; four runs shared one node with 128 cores, with the same distribution of the runs for both versions. Current CP2K master: commit 9db05bb9ed. Pull request: commit ebed3ef683. The four metals Cu, Fe, Al and Al(100) were repeated with commit 37afb6c708, which has the same method in a simpler code structure: same number of SCF steps, same energies to 1E-11 Hartree.

| System | SCF steps, master | SCF steps, pull request | Run time (s), master | Run time (s), pull request | Memory per process (GB), master | Memory per process (GB), pull request |
|---|---|---|---|---|---|---|
| Azurin, Cu(II) site, 39 atoms | not converged in 100 | 60 | 3662 (SCF steps only) | 2379 | 21.9 | 22.7 |
| Stellacyanin, Cu(II) site, 39 atoms | not converged in 100 | 66 | 3559 (SCF steps only) | 2585 | 22.0 | 22.7 |
| Multicopper oxidase, Cu(II) site, 39 atoms | not converged in 100 | 56 | 3529 (SCF steps only) | 2051 | 22.0 | 22.7 |
| [CuCl₄]²⁻ | 63 | 56 | 2202 | 1848 | 21.6 | 22.3 |
| [Cu(NH₃)₄]²⁺ | 63 | 55 | 2118 | 1707 | 21.6 | 22.3 |
| Bulk Cu, `8x8x8` k-points | 29 | 20 | 1805 | 1792 | 2.4 | 2.5 |
| Bulk Fe, `8x8x8` k-points | 36 | 29 | 487 | 450 | 2.0 | 2.2 |
| Bulk Al, `8x8x8` k-points | 14 | 13 | 128 | 110 | 1.3 | 1.4 |
| Al(100) slab, 8 layers, periodic in x and y, `6×6` k-points | 52 | 37 | 62 | 53 | 0.9 | 1.0 |
| FeO, `4x4x4` k-points | not converged in 200 | not converged in 200 | 2359 | 2392 | 2.3 | 2.3 |

The run stops when the SCF does not converge in 100 steps, before the memory is printed. The memory of the current CP2K master for the three protein sites is therefore from a second run with 15 SCF steps and `IGNORE_CONVERGENCE_FAILURE T`. In bulk Cu and Fe, most of the run time is spent before the first SCF step (RI-RS coefficients), so fewer SCF steps do not shorten the run.

FeO starts from the atomic guess. The two runs approach different SCF solutions, and neither reaches the threshold.

A larger Cu(II) complex (42 atoms, cell of 30 Å, structure not included here) was also calculated, with the 11-electron pseudopotentials GTH-PBE and GTH-PBE0 and the 19-electron pseudopotential GTH-PBE of copper. With 11 electrons, the current CP2K master does not converge in 200 steps (`BETA 0.5`). With the pull request, the SCF converges in 152 steps (GTH-PBE) and 193 steps (GTH-PBE0) with `BETA 0.5`, and in 60 steps (both) with `BETA 0.1`. With 19 electrons, the pull request converges in 37 steps with `BETA 0.1`; the current CP2K master does not converge. The strong damping of long-wavelength changes with `BETA 0.5` slows down the end of the SCF in such a large cell.

The copper sites are cut from the crystal structures 4AZU (azurin), 1X9R (stellacyanin) and 4NER (multicopper oxidase): the copper atom and its four ligands, saturated with hydrogen atoms.

## Files

`<system>/master` and `<system>/pull_request` hold input and output of every run; the geometry is in `<system>/`. Paths and user names in the outputs are replaced by placeholders. `scf_convergence_plot.py` draws the figure.
