#!/usr/bin/env python3
"""Besar sampel untuk validasi kasus praktik TumTul (Studi VALID-TumTul).

Tahap 1: uji binomial eksak satu sisi, H0 Top-3 <= 0,65 vs H1 = 0,75 (alpha 0,025).
Tahap 2: simulasi studi pembaca silang (multi-reader multi-case), dianalisis dengan
         ANOVA Obuchowski-Rockette (pembaca dan kasus acak, derajat bebas Hillis).

Semua parameter Tahap 2 adalah ASUMSI peneliti, bukan data. Jalankan ulang setelah
data Tahap 1 tersedia. Kebutuhan: numpy, scipy.  Pemakaian: python3 tools/sample_size_p1.py
"""
import numpy as np
from scipy import optimize, special, stats

SEED = 20261110
NSIM = 2000


# ---------- Tahap 1 ----------
def exact_test(n, p0, p1, alpha=0.025):
    """Batas tolak, power eksak, dan alpha eksak uji binomial satu sisi."""
    k = np.arange(n + 1)
    crit = int(k[stats.binom.sf(k - 1, n, p0) <= alpha].min())
    return crit, float(stats.binom.sf(crit - 1, n, p1)), float(stats.binom.sf(crit - 1, n, p0))


def wilson(k, n, z=1.959964):
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return c - h, c + h


# ---------- Tahap 2 ----------
def calibrate(rng, p_un, p_ai, sr, sc, srt, sct, nmc=400000):
    """Cari intersep dan efek kondisi (skala logit) yang memberi rerata marginal p_un dan p_ai."""
    zr, zc, zrt, zct = (rng.normal(size=nmc) for _ in range(4))
    a = optimize.brentq(lambda v: special.expit(v + sr * zr + sc * zc).mean() - p_un, -6, 6)
    if p_ai == p_un:
        return a, 0.0
    b = optimize.brentq(
        lambda v: special.expit(a + v + sr * zr + sc * zc + srt * zrt + sct * zct).mean() - p_ai, -6, 6)
    return a, b


def or_test(x):
    """Uji Obuchowski-Rockette untuk dua kondisi; x berukuran (2, pembaca, kasus), biner."""
    T, R, C = x.shape
    th = x.mean(axis=2)
    ti, tj, tt = th.mean(axis=1, keepdims=True), th.mean(axis=0, keepdims=True), th.mean()
    mst = R * ((ti - tt) ** 2).sum() / (T - 1)
    mstr = ((th - ti - tj + tt) ** 2).sum() / ((T - 1) * (R - 1))
    cov = np.cov(x.reshape(T * R, C)) / C
    it, ir = np.repeat(np.arange(T), R), np.tile(np.arange(R), T)
    same_t, same_r = it[:, None] == it[None, :], ir[:, None] == ir[None, :]
    cov2, cov3 = cov[same_t & ~same_r].mean(), cov[~same_t & ~same_r].mean()
    den = mstr + max(R * (cov2 - cov3), 0.0)
    if den <= 0:
        return 1.0
    ddf = den ** 2 / (mstr ** 2 / ((T - 1) * (R - 1))) if mstr > 0 else 1e6
    return float(stats.f.sf(mst / den, T - 1, ddf))


def power(rng, R, C, p_un, p_ai, sr=0.4, sc=1.2, srt=0.25, sct=0.5, nsim=NSIM):
    """sr, sc: simpangan baku pembaca dan kasus; srt, sct: interaksi dengan kondisi (skala logit)."""
    a, b = calibrate(rng, p_un, p_ai, sr, sc, srt, sct)
    rej = 0
    for _ in range(nsim):
        r, c = rng.normal(0, sr, R)[:, None], rng.normal(0, sc, C)[None, :]
        rt, ct = rng.normal(0, srt, R)[:, None], rng.normal(0, sct, C)[None, :]
        p0, p1 = special.expit(a + r + c), special.expit(a + b + r + c + rt + ct)
        x = np.stack([rng.random((R, C)) < p0, rng.random((R, C)) < p1]).astype(float)
        rej += or_test(x) < 0.05
    return rej / nsim


if __name__ == "__main__":
    print("== Tahap 1: H0 0,65; alpha satu sisi 0,025 ==")
    for n in (180, 200, 220, 240):
        crit, pw75, al = exact_test(n, 0.65, 0.75)
        pw76 = exact_test(n, 0.65, 0.76)[1]
        print(f"n={n}: tolak H0 bila benar >= {crit} ({crit / n:.1%}); power 75%: {pw75:.1%}; 76%: {pw76:.1%}; alpha eksak {al:.4f}")
    lo, hi = wilson(150, 200)
    print(f"150/200: IK 95% Wilson {lo:.1%} - {hi:.1%}")

    print("\n== Tahap 2: 12 pembaca x 80 kasus, alpha dua sisi 0,05 ==")
    rng = np.random.default_rng(SEED)
    big = dict(sr=0.6, sc=1.5, srt=0.4, sct=0.8)
    print(f"selisih 15 poin (55->70), dasar        : {power(rng, 12, 80, .55, .70):.1%}")
    print(f"selisih 10 poin (55->65), dasar        : {power(rng, 12, 80, .55, .65):.1%}")
    print(f"selisih 10 poin, variabilitas besar    : {power(rng, 12, 80, .55, .65, **big):.1%}")
    print(f"selisih  8 poin (55->63), dasar        : {power(rng, 12, 80, .55, .63):.1%}")
    print(f"subkelompok 6 pembaca, 10 poin, besar  : {power(rng, 6, 80, .55, .65, **big):.1%}")
    print(f"galat tipe I (tanpa efek), dasar       : {power(rng, 12, 80, .55, .55, nsim=4000):.1%}")
