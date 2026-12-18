# CERN Open Data – Computational Physics Analyses

Hands-on particle-physics analyses using public data from the CERN Open Data portal
(https://opendata.cern.ch), written in Python.

| # | Analysis | Physics |
|---|---|---|
| 00 | [Dimuon invariant-mass spectrum](00-dimuon-spectrum/) | J/ψ, Υ, Z resonances; Z line-shape fit (Breit-Wigner, Voigt) |

## Setup
```bash
python -m pip install -r 00-dimuon-spectrum/requirements.txt
```
On Windows use `py` instead of `python`.

Raw data files are downloaded on first run and are not committed (see `.gitignore`).
