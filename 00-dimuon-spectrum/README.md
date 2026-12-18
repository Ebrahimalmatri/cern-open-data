# CMS Open Data: Dimuon Invariant-Mass Spectrum

**Idea:** Take 100,000 proton-proton collisions recorded by the CMS detector at CERN
(2011, √s = 7 TeV) that contain two muons. From the energy and momentum of the two
muons, compute the **invariant mass** of the parent particle that decayed into them.
The distribution of this mass shows **resonance peaks** at the masses of known
particles: J/ψ (3.1 GeV), Υ (9.46 GeV), Z (91.19 GeV), and lighter mesons (ρ/ω, φ).

Dataset: *Events with two muons from 2011*, CMS Open Data, record 545
(https://opendata.cern.ch/record/545).

## Analysis steps (`dimuon.py`)
1. **`load`** – download the CSV from opendata.cern.ch (one row per event: E, px, py, pz,
   charge Q for each muon).
2. **Opposite-sign selection** – keep μ⁺μ⁻ pairs only (`Q1 * Q2 < 0`); a neutral parent
   decays into opposite-charge muons.
3. **`invariant_mass`** – special relativity: M² = (E₁+E₂)² − |p₁+p₂|² (natural units, c = 1).
4. **`plot_spectrum`** – log-log histogram so every peak from 0.3 to 200 GeV is visible.
5. **`fit_z`** – fit the Z peak (70–110 GeV) with two models:
   - **Relativistic Breit-Wigner** + linear background: theoretical line shape of an unstable particle.
   - **Voigt profile** (Breit-Wigner ⊗ Gaussian detector resolution) + linear background:
     separates the natural width Γ from the detector smearing σ_res.

## Results
| Model | M_Z [GeV] | Γ_Z [GeV] | χ²/ndf |
|---|---|---|---|
| Breit-Wigner | 90.82 ± 0.04 | 3.85 ± 0.10 | 115/75 |
| Voigt | 90.77 ± 0.04 | 2.81 ± 0.20 (σ_res = 1.14) | 100/74 |
| PDG | 91.188 | 2.495 | |

The plain Breit-Wigner width is inflated by detector resolution; the Voigt fit recovers a
width close to the PDG value. The ~0.4 GeV mass shift is consistent with the momentum
scale calibration of this educational sample (not corrected here).

## Run
```bash
pip install -r requirements.txt
python dimuon.py              # downloads data to data/, writes plots/
```
