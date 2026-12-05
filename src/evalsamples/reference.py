"""Reference calculations for each problem.

Each function returns the value the reference solution reaches, computed from
first principles, so the stated answers can be checked automatically.
"""
from __future__ import annotations

import math

G = 9.81  # m s^-2
K_E = 8.9875517923e9  # Coulomb constant, N m^2 C^-2
R_GAS = 8.314462618  # J mol^-1 K^-1


def incline_with_friction(m=2.0, theta_deg=30.0, mu_k=0.20, length=3.0):
    """Block released from rest on a rough incline.

    Returns (acceleration m/s^2, time to slide the length s, final speed m/s).
    The mass cancels; it is kept as an argument to make that explicit.
    """
    th = math.radians(theta_deg)
    a = G * (math.sin(th) - mu_k * math.cos(th))
    if a <= 0:
        raise ValueError("static case: the block does not slide")
    t = math.sqrt(2 * length / a)
    return a, t, a * t


def infinite_well_position_spread(n=1):
    """Position uncertainty of state n in an infinite well of width L, in units of L."""
    x2 = 1 / 3 - 1 / (2 * (n * math.pi) ** 2)
    return math.sqrt(x2 - 0.25)


def schottky_peak():
    """Peak of the two-level heat capacity C/(N k) = x^2 e^x / (1 + e^x)^2, x = eps/(k T).

    Returns (k T_peak / eps, C_max / (N k)). Solved by bisection on dC/dx = 0,
    which reduces to x tanh(x / 2) = 2.
    """
    lo, hi = 1.0, 4.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if mid * math.tanh(mid / 2) - 2 > 0:
            hi = mid
        else:
            lo = mid
    x = 0.5 * (lo + hi)
    c = x * x * math.exp(x) / (1 + math.exp(x)) ** 2
    return 1 / x, c


def field_inside_charged_sphere(q=5.0e-9, radius=0.10, r=0.05):
    """Electric field (N/C) inside a uniformly charged solid sphere."""
    if r >= radius:
        return K_E * q / r**2
    return K_E * q * r / radius**3


def thin_film_min_thickness(wavelength=600e-9, n_film=1.33):
    """Smallest non-zero thickness (m) giving constructive reflection for a film in air.

    One reflection (air to film) has a half-wave phase shift, so
    2 n t = (m + 1/2) lambda; the smallest thickness has m = 0.
    """
    return wavelength / (4 * n_film)


def adiabatic_expansion_work(n_mol=1.0, t1=300.0, volume_ratio=2.0, gamma=5 / 3):
    """Work done BY a monatomic ideal gas in a reversible adiabatic expansion (J).

    Returns (final temperature K, work J).
    """
    t2 = t1 * volume_ratio ** (1 - gamma)
    cv = R_GAS / (gamma - 1)
    return t2, n_mol * cv * (t1 - t2)


def critically_damped(t=1.0, omega=2.0, x0=1.0, v0=0.0):
    """x(t) for x'' + 2 omega x' + omega^2 x = 0 (critical damping)."""
    return (x0 + (v0 + omega * x0) * t) * math.exp(-omega * t)


def bayes_positive_predictive(prevalence=0.01, sensitivity=0.95, specificity=0.90):
    """P(disease | positive test)."""
    tp = prevalence * sensitivity
    fp = (1 - prevalence) * (1 - specificity)
    return tp / (tp + fp)


def rc_lowpass(r=1.0e3, c=100e-9, f=10e3):
    """First-order RC low-pass: (cut-off frequency Hz, |H| at f, gain in dB at f)."""
    fc = 1 / (2 * math.pi * r * c)
    mag = 1 / math.sqrt(1 + (f / fc) ** 2)
    return fc, mag, 20 * math.log10(mag)


def cantilever_tip_deflection(p=500.0, length=1.0, e_mod=200e9, b=0.020, h=0.040):
    """Tip deflection (m) of a cantilever with a tip load, bending about the strong axis.

    b is the width, h the depth in the direction of the load: I = b h^3 / 12.
    """
    i_area = b * h**3 / 12
    return p * length**3 / (3 * e_mod * i_area)
