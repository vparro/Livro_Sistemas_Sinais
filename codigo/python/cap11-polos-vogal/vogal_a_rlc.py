"""Capitulo 8 -- A vogal "a" como um RLC (modelo fonte-filtro).

Polos do modelo G(s) = 13077/(s^2 + 1150 s + 2,137e7), resposta ao impulso,
sintese da vogal com um trem de pulsos glotais (pitch de 130 Hz) e
os valores de R, L e C de um circuito que "soa" como a vogal.
Gera vogal_a_sintetizada.wav para ouvir.
"""
import numpy as np
from scipy.io import wavfile

num, den = 13077.0, [1.0, 1150.0, 2.137e7]
p = np.roots(den)
sigma, wd = -p[0].real, abs(p[0].imag)
wn = np.sqrt(den[2]); zeta = den[1]/(2*wn)
print("polos:", np.round(p, 1))
print(f"f oscilacao = {wd/2/np.pi:.0f} Hz, zeta = {zeta:.3f}, ts(2%) = {4/sigma*1e3:.1f} ms")

# resposta ao impulso h(t) = (num/wd) e^{-sigma t} sin(wd t)
fs = 44100; t = np.arange(0, 0.5, 1/fs)
h = num/wd*np.exp(-sigma*t)*np.sin(wd*t)

# fonte: trem de impulsos a 130 Hz (pregas vocais); filtro: G(s)
f0 = 130.0
x = np.zeros_like(t); x[(np.arange(0, t[-1], 1/f0)*fs).astype(int)] = 1.0
y = np.convolve(x, h)[:len(t)]
y = 0.8*y/np.max(np.abs(y))
wavfile.write("vogal_a_sintetizada.wav", fs, (y*32767).astype(np.int16))

# o mesmo modelo em um RLC serie com L = 10 mH
L = 10e-3; C = 1/(L*wn**2); R = den[1]*L
print(f"RLC: L = {L*1e3:.0f} mH, C = {C*1e6:.2f} uF, R = {R:.1f} ohm")
