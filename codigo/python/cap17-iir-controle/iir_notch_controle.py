"""Capitulo 14 -- Filtros IIR, osciladores e controle.

1) Suavizacao exponencial y[n] = a y[n-1] + (1-a) x[n]: uma multiplicacao
   por amostra contra M da media movel.
2) Filtro notch de 60 Hz a fs = 8 kHz (zeros no circulo, polos com r = 0,99):
   remove o zumbido da rede de uma vogal sintetica.
3) Controle: planta instavel 1/(s-1) discretizada com segurador (T = 0,1 s)
   e controlador proporcional K. Polo em malha fechada e faixa de K estavel.
"""
import numpy as np
from scipy.signal import lfilter, freqz

# 1) suavizacao exponencial: constante de tempo ~ 1/(1-a) amostras
a = 0.9
print(f"suavizacao exponencial a = {a}: constante de tempo ~ {1/(1-a):.0f} amostras")

# 2) notch de 60 Hz
fs, f0, r = 8000.0, 60.0, 0.99
W0 = 2*np.pi*f0/fs
b = [1.0, -2*np.cos(W0), 1.0]
den = [1.0, -2*r*np.cos(W0), r**2]
for f in (0.0, 60.0, 120.0, 730.0):
    _, H = freqz(b, den, worN=[2*np.pi*f/fs])
    print(f"notch: |H| em {f:5.0f} Hz = {abs(H[0]):.4f}")
print(f"largura do notch (-3 dB) ~ {(1-r)*fs/np.pi:.0f} Hz")
print(f"coeficientes: b = {np.round(b, 5)}, a = {np.round(den, 5)}")

t = np.arange(int(fs))/fs
vogal = np.exp(-575*(t % (1/130)))*np.sin(4587*(t % (1/130)))   # pulsos a 130 Hz
zumbido = 0.5*np.sin(2*np.pi*60*t)
y = lfilter(b, den, vogal + zumbido)
resto = y[4000:] - lfilter(b, den, vogal)[4000:]
print(f"zumbido: amplitude 0,5 antes, {np.max(np.abs(resto)):.1e} depois")

# 3) controle digital da planta 1/(s-1)
T = 0.1
p, g = np.exp(T), np.exp(T) - 1                     # G(z) = (e^T - 1)/(z - e^T)
Kmax = (p + 1)/g
print(f"planta discreta: polo {p:.4f}; estavel para 1 < K < {Kmax:.2f}")
for K in (0.5, 2.0, 10.0, 19.0, 21.0):
    zc = p - K*g
    print(f"K = {K:4.1f}: polo em malha fechada z = {zc:+.3f}, "
          f"{'estavel' if abs(zc) < 1 else 'instavel'}, y final = "
          f"{K*g/(1 - zc) if abs(zc) < 1 else float('nan'):.3f}")
