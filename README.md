# Density mixing with hybrid functionals in CP2K

Benchmark of the pull request "Mix the density matrix together with the density for hybrid functionals".

Broyden, Pulay and multisecant mixing mix the electron density on the grid. Hartree-Fock exchange is computed from the density matrix, which the current CP2K master does not mix. With the pull request, both are mixed with the same coefficients.

![SCF convergence](scf_convergence.png)

## All test cases

HSE06 with RI-RS Hartree-Fock exchange, `METHOD BROYDEN_MIXING`, `ALPHA 0.2`, `BETA 0.5`, `EPS_SCF 1.0E-7`. Every run used 4 MPI ranks with 8 threads each; four to six runs shared one node with 192 cores. The run time per step therefore depends on the other runs of the node: in the pull request runs of the two small complexes, where five molecules ran at the same time, the Fourier transforms (not changed by the pull request) took about 25 % more time per call. Current CP2K master: commit c9a0c4545 (the revision number in the outputs is the one of the first configuration of the build directory).

| System | SCF steps, master | SCF steps, pull request | Run time (s), master | Run time (s), pull request | Memory per process (GB), master | Memory per process (GB), pull request |
|---|---|---|---|---|---|---|
| Azurin, Cu(II) site, 39 atoms | not converged in 100 | 56 | 1170 (SCF steps only) | 694 | not printed | 22.7 |
| Stellacyanin, Cu(II) site, 39 atoms | not converged in 100 | 63 | 1122 (SCF steps only) | 728 | not printed | 22.8 |
| Multicopper oxidase, Cu(II) site, 39 atoms | not converged in 100 | 57 | 1154 (SCF steps only) | 687 | not printed | 22.8 |
| [CuCl₄]²⁻ | 60 | 54 | 526 | 600 | 21.7 | 22.4 |
| [Cu(NH₃)₄]²⁺ | 69 | 56 | 620 | 623 | 21.7 | 22.4 |
| Bulk Cu, `8x8x8` k-points | 29 | 20 | 943 | 707 | 2.5 | 2.6 |
| Bulk Fe, `8x8x8` k-points | 36 | 29 | 294 | 237 | 2.1 | 2.3 |
| Bulk Al, `8x8x8` k-points | 14 | 13 | 50 | 51 | 1.4 | 1.4 |
| Al(100) slab, 8 layers, periodic in x and y, `6×6` k-points | 52 | 37 | 35 | 27 | 0.9 | 1.0 |
| FeO, `4x4x4` k-points | not converged in 200 | not converged in 200 | 1090 | 909 | 2.3 | 2.4 |

FeO starts from the atomic guess. The two runs approach different SCF solutions, and neither reaches the threshold.

A larger Cu(II) complex (42 atoms, cell of 30 Å, structure not included here) was also calculated, with the 11-electron pseudopotentials GTH-PBE and GTH-PBE0 and the 19-electron pseudopotential GTH-PBE of copper. With 11 electrons, the current CP2K master does not converge in 200 steps (`BETA 0.5`). With the pull request, the SCF converges in 152 steps (GTH-PBE) and 193 steps (GTH-PBE0) with `BETA 0.5`, and in 60 steps (both) with `BETA 0.1`. With 19 electrons, the pull request converges in 37 steps with `BETA 0.1`; the current CP2K master does not converge. The strong damping of long-wavelength changes with `BETA 0.5` slows down the end of the SCF in such a large cell.

The copper sites are cut from the crystal structures 4AZU (azurin), 1X9R (stellacyanin) and 4NER (multicopper oxidase): the copper atom and its four ligands, saturated with hydrogen atoms.

## Files

`<system>/master` and `<system>/pull_request` hold input and output of every run; the geometry is in `<system>/`. Paths and user names in the outputs are replaced by placeholders. `scf_convergence_plot.py` draws the figure.
