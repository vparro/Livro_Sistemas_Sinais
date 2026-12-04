"""rlc_fourier_laplace.py -- Capitulo 7, Transformada de Laplace.

O mesmo circuito RLC serie visto em Laplace e em Fourier.
L = 10 H, R = 6,28 ohm, C = 2,53 mF: f0 = 1 Hz, banda de 0,1 Hz.
H(s) = 39,5 / (s^2 + 0,628 s + 39,5)
"""
import numpy as np
import matplotlib.pyplot as plt
from scipy.signal import residue

num, den = [39.5], [1, 0.628, 39.5]

# 1) Laplace: polos e resposta ao impulso por fracoes parciais
r, p, _ = residue(num, den)              # H(s) = sum r_i / (s - p_i)
print("polos:", np.round(p, 3))
t = np.linspace(0, 15, 3000)
h = np.real(sum(ri * np.exp(pi * t) for ri, pi in zip(r, p)))

# 2) Fourier: como os polos estao a esquerda, basta fazer s = j*w
f = np.linspace(0.1, 4, 2000)
w = 2 * np.pi * f
H = np.polyval(num, 1j * w) / np.polyval(den, 1j * w)
k = np.argmax(np.abs(H))
print(f"pico de |H| = {abs(H[k]):.2f} em f = {f[k]:.3f} Hz")

fig, ax = plt.subplots(2, 1)
ax[0].plot(f, np.abs(H)); ax[0].set_xlabel("f (Hz)"); ax[0].grid(True)
ax[1].plot(t, h);         ax[1].set_xlabel("t (s)");  ax[1].grid(True)
plt.show()
