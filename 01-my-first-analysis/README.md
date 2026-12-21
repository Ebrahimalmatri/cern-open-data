# 01 · My first analysis: dimuon mass spectrum, the Z, J/ψ and the three Υ states

This is my first analysis of real data from CERN. I wrote it step by step in Google Colab, using CMS collision data from the CERN Open Data portal.

I'm still a beginner in particle physics, so I worked through it with help from Claude (Anthropic's AI assistant) as a learning guide: it explained the physics and helped me understand and debug each step.

**Notebook:** [`dimuon_first_analysis.ipynb`](dimuon_first_analysis.ipynb) (outputs and plots are saved in it, so GitHub shows them directly).

## Data
CMS 2011 `Dimuon_DoubleMu.csv` (100,000 events, 21 columns) from CERN Open Data:
https://opendata.cern.ch/record/545
The notebook reads it straight from that URL, so nothing needs to be downloaded or uploaded.

## Steps
1. Load the CSV with pandas.
2. Compute the invariant mass of the two muons myself and compare it with the `M` column.
3. Plot the spectrum on log-log axes and mark the J/ψ (3.1 GeV), Υ (9.46 GeV) and Z (91.19 GeV) peaks.
4. Zoom on 70–110 GeV and fit a Gaussian with `scipy.optimize.curve_fit`.
5. **Part 2:** zoom on the J/ψ (2–4 GeV) and Υ (8–12 GeV) regions. The Υ region shows three states: Υ(1S), Υ(2S), Υ(3S).
6. Fit each peak with a Gaussian **plus a straight-line background**, and get the ± uncertainty from the fit covariance.
7. **Part 3:** fit Υ(1S), Υ(2S) and Υ(3S) together (three Gaussians + line) and compute the mass differences.

## Result
| Particle | My fit [GeV] | Official (PDG) [GeV] | Difference |
|---|---|---|---|
| Z | **90.81** | 91.19 | −0.42% |
| J/ψ | **3.0931 ± 0.0004** | 3.0969 | −0.12% |
| Υ(1S) | **9.4437 ± 0.0028** | 9.4604 | −0.18% |
| Υ(2S) | **10.0141 ± 0.0129** | 10.0234 | −0.09% |
| Υ(3S) | **10.3459 ± 0.0136** | 10.3551 | −0.09% |
| Υ(2S) − Υ(1S) | **0.5688 ± 0.013** | 0.5630 | within ± |
| Υ(3S) − Υ(1S) | **0.9006 ± 0.014** | 0.8947 | within ± |

All three masses come out slightly low, by much more than the statistical uncertainty. That points to a **systematic** effect rather than chance: the muon momentum scale of this educational sample is a bit low, and muons can lose energy by radiating a photon (FSR).
The Υ mass **differences** agree with the official values within their uncertainty, because that shift cancels when two masses are subtracted.

For the Z, a Gaussian is only an approximation: the real Z line shape (Breit-Wigner) and photon radiation from the muons pull the peak slightly down. See [`00-dimuon-spectrum`](../00-dimuon-spectrum/) for a Breit-Wigner / Voigt fit.

## Run
Open the notebook in Google Colab (everything is preinstalled there), or locally:
```bash
pip install -r requirements.txt
jupyter notebook dimuon_first_analysis.ipynb
```
