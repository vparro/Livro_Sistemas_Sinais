"""Capitulo 15 -- Extraindo caracteristicas: pitch, formantes e afinacao.

1) Sintetiza a sequencia "a e i o u" (0,4 s cada) com o modelo fonte-filtro:
   pulsos glotais a f0 e dois ressonadores (F1 e F2) em cascata, a fs = 8 kHz.
2) Janelas de 30 ms com 50 % de sobreposicao (Hann).
3) Em cada janela: pitch pela autocorrelacao; formantes pelos angulos dos
   polos de um modelo de predicao linear (LPC) de ordem 8.
4) Afinacao em cents em relacao a 440 Hz.
Com o argumento "figura", grava o espectrograma em PDF para o livro.
"""
import sys
import numpy as np
from scipy.signal import lfilter
from scipy.linalg import solve_toeplitz

fs = 8000
vogais = {"a": (730, 1090), "e": (530, 1840), "i": (270, 2290),
          "o": (570, 840), "u": (300, 870)}         # F1, F2 (Hz)
f0, dur = 110.0, 0.4                                # La2, duas oitavas abaixo de 440 Hz

def ressonador(f, banda=80.0):
    r = np.exp(-np.pi*banda/fs); W = 2*np.pi*f/fs
    return [1.0], [1.0, -2*r*np.cos(W), r**2]

sinal = []
for v, (F1, F2) in vogais.items():
    n = int(dur*fs)
    x = np.zeros(n); x[::int(round(fs/f0))] = 1.0      # pulsos glotais
    for F in (F1, F2):
        b, a = ressonador(F); x = lfilter(b, a, x)
    sinal.append(x/np.max(np.abs(x)))
s = np.concatenate(sinal)
s += 0.003*np.random.default_rng(0).standard_normal(len(s))

N = int(0.030*fs); passo = N//2
jan = np.hanning(N)
def lpc(x, p=8):
    r = np.correlate(x, x, "full")[len(x)-1:len(x)+p]
    a = solve_toeplitz(r[:p], r[1:p+1])
    return np.concatenate(([1.0], -a))

tempos, F1s, F2s, pitches = [], [], [], []
for ini in range(0, len(s) - N, passo):
    q = s[ini:ini+N]*jan
    ac = np.correlate(q, q, "full")[N-1:]
    lo, hi = int(fs/400), int(fs/60)                  # pitch entre 60 e 400 Hz
    pitches.append(fs/(lo + np.argmax(ac[lo:hi])))
    q = lfilter([1, -0.9], 1, q)                      # pre-enfase
    raizes = np.roots(lpc(q))
    raizes = raizes[(raizes.imag > 0) & (np.abs(raizes) > 0.85)]
    f = np.sort(np.angle(raizes)*fs/(2*np.pi))
    f = f[f > 150]
    if len(f) >= 2:
        tempos.append((ini + N/2)/fs); F1s.append(f[0]); F2s.append(f[1])

tempos, F1s, F2s = map(np.array, (tempos, F1s, F2s))
for k, (v, (F1, F2)) in enumerate(vogais.items()):
    sel = (tempos > k*dur + 0.05) & (tempos < (k+1)*dur - 0.05)
    print(f"/{v}/: F1 = {np.median(F1s[sel]):4.0f} Hz (real {F1}), "
          f"F2 = {np.median(F2s[sel]):4.0f} Hz (real {F2})")
p = np.median(pitches)
print(f"pitch = {p:.1f} Hz; afinacao em relacao a 440 Hz: {1200*np.log2(p/440):+.0f} cents "
      f"({1200*np.log2(p/440)/100:+.1f} semitons)")

if len(sys.argv) > 1 and sys.argv[1] == "figura":
    import matplotlib; matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 8})
    fig, ax = plt.subplots(figsize=(4.4, 2.0))
    ax.specgram(s, NFFT=N, Fs=fs, noverlap=N - passo, window=jan, cmap="Greys",
                vmin=-110, vmax=-20)
    ax.plot(tempos, F1s, ".", ms=2.5, color="#1f5a8a")
    ax.plot(tempos, F2s, ".", ms=2.5, color="#c97b12")
    for k, v in enumerate(vogais):
        ax.text(k*dur + dur/2, 3300, f"/{v}/", ha="center", fontsize=8)
    ax.set_ylim(0, 3600); ax.set_xlabel("t (s)"); ax.set_ylabel("f (Hz)")
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    fig.tight_layout(); fig.savefig("espectrograma.pdf")
