# CERN Open Data – Computational Physics Analyses

Hands-on particle-physics analyses using public data from the CERN Open Data portal
(https://opendata.cern.ch), written in Python.

| # | Analysis | Physics |
|---|---|---|
| 00 | [Dimuon invariant-mass spectrum](00-dimuon-spectrum/) | J/ψ, Υ, Z resonances; Z line-shape fit (Breit-Wigner, Voigt) |
| 01 | [My first analysis (notebook)](01-my-first-analysis/) | Invariant mass by hand, log-log spectrum; Gaussian + background fits: Z 90.81, J/ψ 3.093, Υ(1S) 9.444 GeV; three-peak fit of Υ(1S, 2S, 3S) |

## Repository layout
Each CERN project lives in its own numbered folder with a `README.md` (idea, steps, result) and a `requirements.txt`.

## Setup
```bash
python -m pip install -r 00-dimuon-spectrum/requirements.txt
python -m pip install -r 01-my-first-analysis/requirements.txt
```
On Windows use `py` instead of `python`. The notebooks also run as-is in Google Colab.

Raw data files are not committed (see `.gitignore`); each folder's README links to the dataset on opendata.cern.ch.
