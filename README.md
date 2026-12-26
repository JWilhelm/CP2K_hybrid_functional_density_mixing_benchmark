# Density mixing with hybrid functionals in CP2K

Benchmark of the pull request "Mix the density matrix together with the density for hybrid functionals".

Broyden, Pulay and multisecant mixing mix the electron density on the grid. Hartree-Fock exchange is computed from the density matrix, which the current CP2K master does not mix. With the pull request, both are mixed with the same coefficients.

![SCF convergence](scf_convergence.png)

## All test cases

HSE06 with RI-RS Hartree-Fock exchange, `METHOD BROYDEN_MIXING`, `ALPHA 0.2`, `BETA 0.5`, `EPS_SCF 1.0E-7`. Every run used 4 MPI ranks with 8 threads each; six runs shared one node with 192 cores. Current CP2K master: commit 2688309a6d.

| System | SCF steps, master | SCF steps, pull request | Run time (s), master | Run time (s), pull request | Memory per process (GB), master | Memory per process (GB), pull request |
|---|---|---|---|---|---|---|
| Azurin, Cu(II) site, 39 atoms | not converged in 100 | 56 | 1170 (SCF steps only) | 709 | not printed | 22.7 |
| Stellacyanin, Cu(II) site, 39 atoms | not converged in 100 | 63 | 1122 (SCF steps only) | 786 | not printed | 22.9 |
| Multicopper oxidase, Cu(II) site, 39 atoms | not converged in 100 | 57 | 1154 (SCF steps only) | 726 | not printed | 22.8 |
| [CuCl₄]²⁻ | 60 | 54 | 526 | 501 | 21.7 | 22.4 |
| [Cu(NH₃)₄]²⁺ | 69 | 56 | 620 | 525 | 21.7 | 22.4 |
| Bulk Cu, `8x8x8` k-points | 29 | 20 | 943 | 903 | 2.5 | 4.4 |
| Bulk Fe, `8x8x8` k-points | 36 | 29 | 294 | 291 | 2.1 | 4.2 |
| Bulk Al, `8x8x8` k-points | 14 | 15 | 50 | 53 | 1.4 | 2.1 |
| Al(100) slab, 8 layers, periodic in x and y, `6×6` k-points | 52 | 43 | 35 | 28 | 0.9 | 1.2 |
| FeO, `4x4x4` k-points | not converged in 200 | not converged in 200 | 1090 | 1112 | 2.3 | 4.2 |

FeO starts from the atomic guess. The two runs approach different SCF solutions, and neither reaches the threshold.

A larger Cu(II) complex (42 atoms, cell of 30 Å, structure not included here) was also calculated. With an 11-electron pseudopotential and `BETA 0.5`, it does not converge in 100 steps with either version; with `BETA 0.1`, the current CP2K master does not converge in 150 steps and the pull request converges in 58. With a 19-electron pseudopotential, the current CP2K master does not converge with either value; the pull request reaches 4e-6 after 100 steps with `BETA 0.5` and converges in 39 steps with `BETA 0.1`. The strong damping of long-wavelength changes with `BETA 0.5` slows down the end of the SCF in such a large cell.

The copper sites are cut from the crystal structures 4AZU (azurin), 1X9R (stellacyanin) and 4NER (multicopper oxidase): the copper atom and its four ligands, saturated with hydrogen atoms.

## Files

`<system>/master` and `<system>/pull_request` hold input and output of every run; the geometry is in `<system>/`. Paths and user names in the outputs are replaced by placeholders. `scf_convergence_plot.py` draws the figure.
