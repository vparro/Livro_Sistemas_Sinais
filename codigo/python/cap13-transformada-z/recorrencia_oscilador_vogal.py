"""Capitulo 10 -- A transformada Z como memoria do computador.

1) Oscilador digital de 60 Hz com fs = 600 Hz: a recorrencia
   y[k] = 2 cos(W) y[k-1] - y[k-2] reproduz cos(W k) usando so duas memorias.
2) A vogal "a" do Capitulo 8 no sistema embarcado (T = 68,5 us):
   polos z = e^{sT}, recorrencia de segunda ordem e comparacao com T h(kT).
"""
import numpy as np
from scipy.signal import lfilter

# 1) oscilador de 60 Hz
fs, f = 600.0, 60.0
W = 2*np.pi*f/fs                          # pi/5 rad/amostra: 10 amostras por periodo
y = np.zeros(40); y[0], y[1] = 1.0, np.cos(W)    # condicoes iniciais
for k in range(2, len(y)):
    y[k] = 2*np.cos(W)*y[k-1] - y[k-2]   # duas posicoes de memoria
print(f"oscilador: 2cos(W) = {2*np.cos(W):.4f}, erro max = "
      f"{np.max(np.abs(y - np.cos(W*np.arange(40)))):.1e}")

# 2) vogal "a": G(s) = 13077/(s^2 + 1150 s + 2,137e7)
num, den = 13077.0, [1.0, 1150.0, 2.137e7]
s = np.roots(den)[0]; sigma, wd = -s.real, abs(s.imag)
T = 68.5e-6
r, Om = np.exp(-sigma*T), wd*T            # z = e^{sT} = r e^{j Om}
a1, a2 = 2*r*np.cos(Om), r**2
b1 = T*num/wd*r*np.sin(Om)                # invariancia ao impulso: g[k] = T h(kT)
print(f"vogal: fs = {1/T:.0f} Hz, r = {r:.4f}, Om = {Om:.4f} rad (pi/{np.pi/Om:.1f})")
print(f"y[k] = {a1:.4f} y[k-1] - {a2:.4f} y[k-2] + {b1:.3e} x[k-1]")

k = np.arange(200)
x = np.zeros(200); x[0] = 1.0
g = lfilter([0.0, b1], [1.0, -a1, a2], x)     # a mesma recorrencia, via filter
h = T*num/wd*np.exp(-sigma*k*T)*np.sin(wd*k*T)
print(f"erro max entre g[k] e T h(kT): {np.max(np.abs(g - h)):.1e}")
