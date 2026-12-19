# 01 · My first analysis: dimuon mass spectrum and the Z boson

This is my first analysis of real data from CERN. I wrote it step by step in Google Colab, using CMS collision data from the CERN Open Data portal.

I'm still a beginner in particle physics, so I worked through it with help from Claude (Anthropic's AI assistant) as a learning guide: it explained the physics and helped me understand and debug each step.

**Notebook:** [`dimuon_first_analysis.ipynb`](dimuon_first_analysis.ipynb) (outputs and plots are saved in it, so GitHub shows them directly).

## Data
CMS 2011 `Dimuon_DoubleMu.csv` (100,000 events, 21 columns) from CERN Open Data:
https://opendata.cern.ch/record/545
Download it and put it next to the notebook. The CSV is not committed.

## Steps
1. Load the CSV with pandas.
2. Compute the invariant mass of the two muons myself and compare it with the `M` column.
3. Plot the spectrum on log-log axes and mark the J/ψ (3.1 GeV), Υ (9.46 GeV) and Z (91.19 GeV) peaks.
4. Zoom on 70–110 GeV and fit a Gaussian with `scipy.optimize.curve_fit`.

## Result
| | Mass |
|---|---|
| My Gaussian fit | **90.81 GeV** |
| Official (PDG) | 91.19 GeV |

The fit is about 0.4% low. A Gaussian is only an approximation: the real Z line shape (Breit-Wigner) and photon radiation from the muons pull the peak slightly down. See [`00-dimuon-spectrum`](../00-dimuon-spectrum/) for a Breit-Wigner / Voigt fit.

## Run
Open the notebook in Google Colab (everything is preinstalled there), or locally:
```bash
pip install -r requirements.txt
jupyter notebook dimuon_first_analysis.ipynb
```
