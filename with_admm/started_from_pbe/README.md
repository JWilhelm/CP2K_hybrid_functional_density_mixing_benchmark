# Hybrid functionals with ADMM, started from a PBE wavefunction

Calculations for the pull request cp2k/cp2k#7522. HSE06 with ADMM (`ADMM_PURIFICATION_METHOD NONE`) and RI-RS Hartree-Fock exchange, `BROYDEN_MIXING`, `BETA 0.5`, `EPS_SCF 1.0E-7`, k-points. ZnO with OH: PBE0, Γ point, `EPS_SCF 5.0E-6`, system of issue cp2k/cp2k#6473.

![Nine systems](scf_convergence_materials.png)

![Ni started from a given d orbital](scf_convergence_nickel.png)

Folders:

- `from_pbe`: started from PBE (`start_pbe`), `NBUFFER 4` (default), at most 500 SCF steps.
- `given_d_orbital`: started from a PBE+U calculation (`start_pbe_u`) in which the empty minority-spin d orbital is given with `ENFORCE_OCCUPATION` (Ni: z², Ni slab: xy, hcp Co: xz and yz), `NBUFFER 20`, at most 600 SCF steps.
- `ZnO_OH_issue_6473`: started from PBE (`start_pbe`). The run with the current CP2K master is shown up to SCF step 109, where it was not converged.
- `alpha_0.4_NBUFFER_4`: fcc Ni from the given d orbital also converges with the default `NBUFFER 4`.
- `histories.txt`: SCF step, convergence and energy of the runs in the figures; `scf_convergence_plot.py` draws the figures from it.

Versions of CP2K:

- `current_master`: CP2K master of 2 January 2027 (b4bf512fc3).
- `pull_request`: this master with the pull request (`ALPHA 0.4` of the systems in the figures); the other runs were done with the same change on the CP2K master of 29 December 2026.
- `before_7475`: CP2K before cp2k/cp2k#7475. For ADMM with `NONE`, it mixes the density in the same way as the current master.
- `lowest_state_extra_mixing_steps`: an experiment with additional mixing steps that are not part of the pull request.

What to know:

- Ni, hcp Co and the Ni slab do not converge from PBE with any version. Compared with the current CP2K master, with the pull request the energy stays higher (Ni 0.05 eV, hcp Co 0.33 to 0.35 eV per cell) and the remaining error is larger.
- hcp Co does not converge from the given d orbitals either: after 600 steps, the energy with the pull request is 0.31 eV per cell higher than with the current CP2K master.
- The Ni slab needs `NBUFFER 20`; with the default `NBUFFER 4` it does not converge in 600 steps from the given d orbital.
- The run of hcp Co with the pull request and `ALPHA 0.4` was ended after 257 steps, when it no longer improved.
- The PBE calculation of the Ni slab had reached 6E-7 after 500 steps, not the 1E-7 that was asked for. All other PBE calculations are converged.
- The energies of the unconverged Ni slab still change by up to several eV between SCF steps and must not be compared.
- User names, node names and paths are replaced by placeholders. Wavefunction files are not included.

All runs:

| Run | SCF steps | Converged | Last convergence | Energy (Hartree) |
|---|---|---|---|---|
| ZnO_OH_issue_6473/current_master | 111 | no | 9E-03 | -12999.048680 |
| ZnO_OH_issue_6473/pull_request | 34 | yes | 5E-06 | -12999.210955 |
| from_pbe/CoO/alpha_0.1/before_7475 | 208 | yes | 6E-08 | -322.848426 |
| from_pbe/CoO/alpha_0.1/pull_request | 134 | yes | 9E-08 | -322.848426 |
| from_pbe/CoO/alpha_0.4/current_master | 272 | yes | 4E-08 | -322.848426 |
| from_pbe/CoO/alpha_0.4/pull_request | 43 | yes | 9E-08 | -322.848426 |
| from_pbe/Co_fcc/alpha_0.1/before_7475 | 281 | yes | 6E-08 | -145.362119 |
| from_pbe/Co_fcc/alpha_0.1/pull_request | 161 | yes | 1E-07 | -145.362119 |
| from_pbe/Co_fcc/alpha_0.4/current_master | 248 | yes | 7E-08 | -145.362119 |
| from_pbe/Co_fcc/alpha_0.4/pull_request | 63 | yes | 7E-08 | -145.362119 |
| from_pbe/Co_hcp/alpha_0.1/before_7475 | 500 | no | 1E-05 | -290.718754 |
| from_pbe/Co_hcp/alpha_0.1/pull_request | 500 | no | 5E-03 | -290.706038 |
| from_pbe/Co_hcp/alpha_0.4/before_7475 | 500 | no | 4E-06 | -290.718717 |
| from_pbe/Co_hcp/alpha_0.4/current_master | 500 | no | 2E-05 | -290.718667 |
| from_pbe/Co_hcp/alpha_0.4/pull_request | 257 | no | 6E-03 | -290.706629 |
| from_pbe/CrI3_monolayer/alpha_0.1/before_7475 | 100 | yes | 6E-08 | -242.483089 |
| from_pbe/CrI3_monolayer/alpha_0.1/pull_request | 74 | yes | 9E-08 | -242.483098 |
| from_pbe/CrI3_monolayer/alpha_0.4/current_master | 62 | yes | 7E-08 | -242.483102 |
| from_pbe/CrI3_monolayer/alpha_0.4/pull_request | 36 | yes | 8E-08 | -242.483093 |
| from_pbe/CrO2/alpha_0.1/before_7475 | 89 | yes | 3E-08 | -237.751790 |
| from_pbe/CrO2/alpha_0.1/pull_request | 65 | yes | 1E-07 | -237.751793 |
| from_pbe/CrO2/alpha_0.4/current_master | 60 | yes | 3E-08 | -237.751793 |
| from_pbe/CrO2/alpha_0.4/pull_request | 36 | yes | 9E-08 | -237.751793 |
| from_pbe/FeF2/alpha_0.1/before_7475 | 213 | yes | 1E-07 | -344.139373 |
| from_pbe/FeF2/alpha_0.1/pull_request | 143 | yes | 9E-08 | -344.139373 |
| from_pbe/FeF2/alpha_0.4/current_master | 212 | yes | 7E-08 | -344.139373 |
| from_pbe/FeF2/alpha_0.4/pull_request | 58 | yes | 5E-08 | -344.139373 |
| from_pbe/MnF2/alpha_0.1/before_7475 | 33 | yes | 4E-08 | -305.317398 |
| from_pbe/MnF2/alpha_0.1/current_master | 33 | yes | 4E-08 | -305.317398 |
| from_pbe/MnF2/alpha_0.1/pull_request | 40 | yes | 7E-08 | -305.317399 |
| from_pbe/MnF2/alpha_0.4/current_master | 18 | yes | 1E-07 | -305.317384 |
| from_pbe/MnF2/alpha_0.4/pull_request | 15 | yes | 5E-08 | -305.317400 |
| from_pbe/MnO/alpha_0.1/before_7475 | 38 | yes | 8E-08 | -240.262505 |
| from_pbe/MnO/alpha_0.1/current_master | 38 | yes | 8E-08 | -240.262505 |
| from_pbe/MnO/alpha_0.1/pull_request | 43 | yes | 9E-08 | -240.262505 |
| from_pbe/MnO/alpha_0.4/current_master | 20 | yes | 1E-07 | -240.262508 |
| from_pbe/MnO/alpha_0.4/pull_request | 15 | yes | 6E-08 | -240.262505 |
| from_pbe/Ni/alpha_0.1/before_7475 | 500 | no | 2E-06 | -169.182319 |
| from_pbe/Ni/alpha_0.1/pull_request | 500 | no | 7E-04 | -169.180251 |
| from_pbe/Ni/alpha_0.4/before_7475 | 500 | no | 1E-06 | -169.182318 |
| from_pbe/Ni/alpha_0.4/current_master | 500 | no | 1E-06 | -169.182318 |
| from_pbe/Ni/alpha_0.4/pull_request | 500 | no | 7E-04 | -169.180316 |
| from_pbe/NiF2/alpha_0.1/before_7475 | 67 | yes | 9E-08 | -435.512704 |
| from_pbe/NiF2/alpha_0.1/current_master | 61 | yes | 3E-08 | -435.512705 |
| from_pbe/NiF2/alpha_0.1/pull_request | 74 | yes | 9E-08 | -435.512704 |
| from_pbe/NiF2/alpha_0.4/current_master | 58 | yes | 5E-08 | -435.512705 |
| from_pbe/NiF2/alpha_0.4/pull_request | 28 | yes | 9E-08 | -435.512705 |
| from_pbe/Ni_slab/alpha_0.1/before_7475 | 500 | no | 3E-03 | -845.879296 |
| from_pbe/Ni_slab/alpha_0.1/pull_request | 500 | no | 4E-03 | -845.850561 |
| from_pbe/Ni_slab/alpha_0.4/before_7475 | 500 | no | 5E-03 | -845.860239 |
| from_pbe/Ni_slab/alpha_0.4/current_master | 500 | no | 2E-04 | -845.879145 |
| from_pbe/Ni_slab/alpha_0.4/pull_request | 500 | no | 3E-02 | -845.847179 |
| given_d_orbital/Co_hcp/alpha_0.4/current_master | 600 | no | 2E-04 | -290.718640 |
| given_d_orbital/Co_hcp/alpha_0.4/pull_request | 600 | no | 1E-03 | -290.707146 |
| given_d_orbital/Co_hcp/alpha_0.4_NBUFFER_4/pull_request | 600 | no | 2E-03 | -290.707062 |
| given_d_orbital/Ni/alpha_0.1/before_7475 | 73 | yes | 4E-08 | -169.184050 |
| given_d_orbital/Ni/alpha_0.1/pull_request | 32 | yes | 6E-08 | -169.184050 |
| given_d_orbital/Ni/alpha_0.4/current_master | 86 | yes | 8E-08 | -169.184050 |
| given_d_orbital/Ni/alpha_0.4/pull_request | 24 | yes | 6E-08 | -169.184050 |
| given_d_orbital/Ni/alpha_0.4_NBUFFER_4/pull_request | 30 | yes | 7E-08 | -169.184050 |
| given_d_orbital/Ni_slab/alpha_0.1/before_7475 | 600 | no | 2E-01 | -847.786859 |
| given_d_orbital/Ni_slab/alpha_0.1/pull_request | 368 | yes | 9E-08 | -845.879352 |
| given_d_orbital/Ni_slab/alpha_0.4/current_master | 600 | no | 3E-04 | -845.874147 |
| given_d_orbital/Ni_slab/alpha_0.4/pull_request | 198 | yes | 8E-08 | -845.879352 |
| given_d_orbital/Ni_slab/alpha_0.4_NBUFFER_4/pull_request | 600 | no | 7E-05 | -845.879351 |
| given_d_orbital/Ni_slab/lowest_state_extra_mixing_steps | 293 | yes | 8E-08 | -845.887684 |
