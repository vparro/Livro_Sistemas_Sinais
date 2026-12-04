"""Capitulo 13 -- Filtros FIR: do ideal ao projeto por janelas.

1) Media movel de 7 pontos: zeros em multiplos de 2 pi/7 (o ciclo semanal).
2) Passa-baixas ideal com corte Wc = 0,4 pi, truncado em M = 41 coeficientes
   (D = 20) com janelas retangular e de Hamming.
3) Filtra x[n] = cos(0,1 pi n) + 0,5 cos(0,7 pi n) e mede o que sobra
   da componente de 0,7 pi.
Grava as respostas em frequencia (dB) para a figura do livro.
"""
import numpy as np
from scipy.signal import lfilter, freqz

# 1) media movel de 7 pontos
b7 = np.ones(7)/7
for k in range(1, 4):
    w, H = freqz(b7, 1, worN=[2*np.pi*k/7])
    print(f"media de 7 pontos em Omega = 2 pi {k}/7: |H| = {abs(H[0]):.1e}")

# 2) ideal truncado e janelado
Wc, D = 0.4*np.pi, 20
n = np.arange(-D, D + 1)
hd = Wc/np.pi*np.sinc(Wc*n/np.pi)            # sin(Wc n)/(pi n), com hd[0] = Wc/pi
ham = 0.54 - 0.46*np.cos(2*np.pi*np.arange(2*D + 1)/(2*D))
filtros = {"retangular": hd, "hamming": hd*ham}

w = np.linspace(0, np.pi, 512)
resp = {}
for nome, h in filtros.items():
    _, H = freqz(h, 1, worN=w)
    resp[nome] = 20*np.log10(np.abs(H) + 1e-9)
    faixa = w >= 0.5*np.pi
    print(f"{nome:10s}: maior ganho na faixa de rejeicao (Omega >= 0,5 pi) = {resp[nome][faixa].max():.1f} dB")

# 3) filtragem
k = np.arange(400)
x = np.cos(0.1*np.pi*k) + 0.5*np.cos(0.7*np.pi*k)
for nome, h in filtros.items():
    y = lfilter(h, 1, x)[100:]
    resto = y - np.cos(0.1*np.pi*(k[100:] - D))   # atraso de D amostras
    print(f"{nome:10s}: residuo de 0,7 pi = {np.max(np.abs(resto)):.4f}")

with open("fir_janelas.dat", "w") as arq:
    arq.write("W ret ham\n")
    for wi, r, h in zip(w/np.pi, resp["retangular"], resp["hamming"]):
        arq.write(f"{wi:.4f} {max(r, -90):.2f} {max(h, -90):.2f}\n")
