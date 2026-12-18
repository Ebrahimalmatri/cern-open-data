"""CMS Open Data: dimuon invariant-mass spectrum (2011, sqrt(s)=7 TeV).

Usage:
    python dimuon.py                 # download data (if needed), plot, fit Z
    python dimuon.py --csv path.csv  # use a local copy

Data: "Events with two muons from 2011" (CMS Open Data, record 545),
columns: Run, Event, type1, E1, px1, py1, pz1, pt1, eta1, phi1, Q1, (same for muon 2), M.
"""
import argparse
import pathlib
import urllib.request

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit
from scipy.special import voigt_profile

DATA_URL = "https://opendata.cern.ch/record/545/files/Dimuon_DoubleMu.csv"
HERE = pathlib.Path(__file__).resolve().parent

RESONANCES = {  # name: PDG mass in GeV
    r"$\eta$": 0.548, r"$\rho,\omega$": 0.78, r"$\phi$": 1.019,
    r"J/$\psi$": 3.097, r"$\psi$(2S)": 3.686, r"$\Upsilon$": 9.46, "Z": 91.19,
}


def load(csv: pathlib.Path) -> pd.DataFrame:
    if not csv.exists():
        csv.parent.mkdir(parents=True, exist_ok=True)
        print(f"Downloading {DATA_URL} ...")
        urllib.request.urlretrieve(DATA_URL, csv)
    return pd.read_csv(csv)


def invariant_mass(df: pd.DataFrame) -> np.ndarray:
    """Recompute M from the 4-vectors (cross-check of the M column)."""
    E = df.E1 + df.E2
    px, py, pz = df.px1 + df.px2, df.py1 + df.py2, df.pz1 + df.pz2
    return np.sqrt(np.clip(E**2 - px**2 - py**2 - pz**2, 0, None)).to_numpy()


def plot_spectrum(m: np.ndarray, out: pathlib.Path) -> None:
    bins = np.logspace(np.log10(0.3), np.log10(200), 400)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.hist(m, bins=bins, histtype="step", color="#1f4e79", lw=1.2)
    ax.set_xscale("log"); ax.set_yscale("log")
    ax.set_xlabel(r"Dimuon invariant mass $m_{\mu\mu}$ [GeV]")
    ax.set_ylabel("Events / bin")
    ax.set_title("CMS Open Data 2011, opposite-sign dimuons, $\\sqrt{s}$ = 7 TeV")
    ymax = ax.get_ylim()[1]
    for name, mass in RESONANCES.items():
        ax.axvline(mass, color="0.6", ls=":", lw=0.8)
        ax.text(mass, ymax * 0.6, name, rotation=90, ha="right", va="top", fontsize=10)
    fig.tight_layout(); fig.savefig(out, dpi=150); plt.close(fig)


def breit_wigner_bg(x, N, M, G, a, b):
    """Relativistic Breit-Wigner + linear background."""
    gamma = np.sqrt(M**2 * (M**2 + G**2))
    k = 2 * np.sqrt(2) * M * G * gamma / (np.pi * np.sqrt(M**2 + gamma))
    return N * k / ((x**2 - M**2) ** 2 + M**2 * G**2) + a + b * x


def voigt_bg(x, N, M, G, sigma, a, b):
    """Voigt (Breit-Wigner of width G smeared by Gaussian detector resolution sigma) + linear bg."""
    return N * voigt_profile(x - M, sigma, G / 2) + a + b * x


def fit_z(m: np.ndarray, out: pathlib.Path) -> dict:
    sel = m[(m > 70) & (m < 110)]
    counts, edges = np.histogram(sel, bins=80, range=(70, 110))
    x = 0.5 * (edges[1:] + edges[:-1])
    err = np.sqrt(np.maximum(counts, 1))
    p0 = [counts.max() * 50, 91.0, 3.0, 1.0, 0.0]
    popt, pcov = curve_fit(breit_wigner_bg, x, counts, p0=p0, sigma=err, absolute_sigma=True)
    perr = np.sqrt(np.diag(pcov))
    pv, cv = curve_fit(voigt_bg, x, counts, p0=[counts.sum() * 0.5, 91.0, 2.5, 1.5, 1.0, 0.0],
                       sigma=err, absolute_sigma=True, bounds=([0, 85, 0.1, 0.1, -np.inf, -np.inf],
                                                                [np.inf, 97, 10, 10, np.inf, np.inf]))
    ev = np.sqrt(np.diag(cv))
    chi2v = np.sum(((counts - voigt_bg(x, *pv)) / err) ** 2)
    chi2 = np.sum(((counts - breit_wigner_bg(x, *popt)) / err) ** 2)
    ndf = len(x) - len(popt)

    xx = np.linspace(70, 110, 500)
    fig, ax = plt.subplots(figsize=(8, 5.5))
    ax.errorbar(x, counts, yerr=err, fmt="o", ms=3, color="k", label="Data")
    ax.plot(xx, breit_wigner_bg(xx, *popt), color="#c0392b", lw=2,
            label=(f"BW + linear\n$M_Z$ = {popt[1]:.2f} ± {perr[1]:.2f} GeV\n"
                   f"$\\Gamma$ = {popt[2]:.2f} ± {perr[2]:.2f} GeV\n"
                   f"$\\chi^2$/ndf = {chi2:.0f}/{ndf}"))
    ax.plot(xx, voigt_bg(xx, *pv), color="#2471a3", lw=2, ls="--",
            label=(f"Voigt (BW ⊗ resolution) + linear\n$M_Z$ = {pv[1]:.2f} ± {ev[1]:.2f} GeV\n"
                   f"$\\Gamma$ = {pv[2]:.2f} ± {ev[2]:.2f} GeV, $\\sigma_{{res}}$ = {pv[3]:.2f} GeV\n"
                   f"$\\chi^2$/ndf = {chi2v:.0f}/{ndf - 1}"))
    ax.set_xlabel(r"$m_{\mu\mu}$ [GeV]"); ax.set_ylabel("Events / 0.5 GeV")
    ax.set_title("Z → μμ peak fit"); ax.legend(fontsize=8)
    fig.tight_layout(); fig.savefig(out, dpi=150); plt.close(fig)
    return {"M": popt[1], "dM": perr[1], "G": popt[2], "dG": perr[2], "chi2": chi2, "ndf": ndf,
            "Mv": pv[1], "dMv": ev[1], "Gv": pv[2], "dGv": ev[2], "sv": pv[3], "chi2v": chi2v}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", type=pathlib.Path, default=HERE / "data" / "Dimuon_DoubleMu.csv")
    ap.add_argument("--out", type=pathlib.Path, default=HERE / "plots")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    df = load(args.csv)
    os_pairs = df[df.Q1 * df.Q2 < 0]
    m = invariant_mass(os_pairs)
    print(f"{len(df)} events, {len(os_pairs)} opposite-sign; "
          f"max |M_recomputed - M_file| = {np.max(np.abs(m - os_pairs.M.to_numpy())):.3g} GeV")

    plot_spectrum(m, args.out / "dimuon_spectrum.png")
    z = fit_z(m, args.out / "z_fit.png")
    print(f"Z fit: M = {z['M']:.3f} ± {z['dM']:.3f} GeV, Gamma = {z['G']:.3f} ± {z['dG']:.3f} GeV, "
          f"chi2/ndf = {z['chi2']:.1f}/{z['ndf']}  (PDG: 91.188, 2.495)")
    print(f"Voigt fit: M = {z['Mv']:.3f} ± {z['dMv']:.3f} GeV, Gamma = {z['Gv']:.3f} ± {z['dGv']:.3f} GeV, "
          f"sigma_res = {z['sv']:.3f} GeV, chi2/ndf = {z['chi2v']:.1f}/{z['ndf'] - 1}")


if __name__ == "__main__":
    main()
