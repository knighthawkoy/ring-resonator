"""
Ring resonator model at 780 nm (Project 1, Phase 2)

An all-pass ring: one straight waveguide next to one ring.
Light at most wavelengths passes by; at resonance it couples into the ring
and is lost, which shows up as a dip in the transmission.

All numbers below are ASSUMED starting values for a silicon nitride ring.
Replace n_eff and n_g with your own mode-solver results later (Phase 3).
"""

import numpy as np
import matplotlib.pyplot as plt

# ---------------- Parameters (edit these) ----------------
lam0 = 780e-9          # design wavelength [m] (near the Rb D2 line)
n_eff0 = 1.85          # effective index at lam0 (assumed, SiN strip)
n_g = 1.95             # group index (assumed)
R = 100e-6             # ring radius [m]
loss_dB_per_cm = 0.1   # propagation loss [dB/cm]

L = 2 * np.pi * R                                   # ring circumference [m]
alpha = loss_dB_per_cm * 100 * np.log(10) / 10      # power loss [1/m]
a = np.exp(-alpha * L / 2)                          # round-trip field amplitude
kappa2_crit = 1 - a**2                              # power coupling for critical coupling


def n_eff(lam):
    """Effective index with first-order dispersion, set so that n_g is correct."""
    return n_eff0 - (n_g - n_eff0) * (lam - lam0) / lam0


def through_port(lam, kappa2):
    """Power transmission of an all-pass ring."""
    r = np.sqrt(1 - kappa2)                         # self-coupling
    phi = 2 * np.pi * n_eff(lam) * L / lam          # round-trip phase
    num = a**2 - 2 * r * a * np.cos(phi) + r**2
    den = 1 - 2 * r * a * np.cos(phi) + (r * a) ** 2
    return num / den


def fwhm(lam, T):
    """Full width at half depth of a single dip [m]."""
    depth = 1 - T.min()
    half = 1 - depth / 2
    inside = lam[T <= half]
    return inside.max() - inside.min()


# ---------------- Theory (hand-check numbers) ----------------
FSR = lam0**2 / (n_g * L)
Q_i = 2 * np.pi * n_g / (lam0 * alpha)
c = 299792458

print("=== Ring at 780 nm: theory ===")
print(f"Circumference L          = {L*1e6:.1f} um")
print(f"Loss                     = {loss_dB_per_cm} dB/cm  ->  alpha = {alpha:.3f} 1/m")
print(f"FSR                      = {FSR*1e9:.4f} nm  ({c*FSR/lam0**2/1e9:.1f} GHz)")
print(f"Intrinsic Q (Q_i)        = {Q_i:.3e}")
print(f"Critical coupling kappa^2 = {kappa2_crit*100:.3f} %")

# ---------------- Wide view: several resonances ----------------
lam_wide = np.linspace(lam0 - 1.2e-9, lam0 + 1.2e-9, 200000)
T_wide = through_port(lam_wide, kappa2_crit)

# Find the resonance closest to lam0 so the zoom is centered on a real dip
near = np.abs(lam_wide - lam0) < FSR / 2
lam_res = lam_wide[near][np.argmin(T_wide[near])]
# refine the resonance center on a fine grid (the wide grid is too coarse for a sub-pm dip)
lam_fine = np.linspace(lam_res - 0.02e-9, lam_res + 0.02e-9, 400001)
lam_res = lam_fine[np.argmin(through_port(lam_fine, kappa2_crit))]

# ---------------- Zoom: three coupling regimes ----------------
lam_zoom = np.linspace(lam_res - 1.0e-12, lam_res + 1.0e-12, 40001)
cases = {
    "Undercoupled (kappa^2 = 0.5x critical)": 0.5 * kappa2_crit,
    "Critically coupled": kappa2_crit,
    "Overcoupled (kappa^2 = 3x critical)": 3 * kappa2_crit,
}

print("\n=== Simulated resonance near 780 nm ===")
print(f"Resonance wavelength = {lam_res*1e9:.5f} nm")
results = {}
for name, k2 in cases.items():
    # refine center for each case
    T = through_port(lam_zoom, k2)
    width = fwhm(lam_zoom, T)
    Q_L = lam_res / width
    ER = -10 * np.log10(max(T.min(), 1e-12))
    results[name] = (T, Q_L, ER)
    print(f"{name:42s} Q_loaded = {Q_L:.2e}   extinction = {ER:5.1f} dB")

print(f"\nCheck: at critical coupling Q_loaded should be about Q_i/2 = {Q_i/2:.2e}")

# ---------------- Plot ----------------
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 8))

ax1.plot((lam_wide - lam0) * 1e9, T_wide, color="tab:blue", lw=1)
ax1.set_xlabel("Wavelength offset from 780 nm (nm)")
ax1.set_ylabel("Transmission")
ax1.set_title(f"SiN ring, R = {R*1e6:.0f} um, {loss_dB_per_cm} dB/cm: resonances every FSR = {FSR*1e9:.3f} nm")
ax1.set_ylim(-0.05, 1.05)
ax1.grid(alpha=0.3)

colors = ["tab:orange", "tab:green", "tab:purple"]
for (name, (T, Q_L, ER)), col in zip(results.items(), colors):
    ax2.plot((lam_zoom - lam_res) * 1e12, T, color=col, lw=1.5,
             label=f"{name}: Q_L = {Q_L:.1e}")
ax2.set_xlabel("Detuning from resonance (pm)")
ax2.set_ylabel("Transmission")
ax2.set_title("Zoom on one resonance: how coupling changes depth and width")
ax2.set_ylim(-0.05, 1.05)
ax2.grid(alpha=0.3)
ax2.legend(fontsize=8, loc="lower left")

plt.tight_layout()
plt.savefig("ring_780nm.png", dpi=150)
print("\nSaved plot: ring_780nm.png")
