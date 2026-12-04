"""sintese_onda_quadrada.py -- Capitulo 5, Serie de Fourier.

Sintese da onda quadrada de amplitude 1 e periodo 2*pi somando as
N primeiras harmonicas impares: b_n = 4/(n*pi).
"""
import numpy as np
import matplotlib.pyplot as plt

t = np.linspace(-2 * np.pi, 2 * np.pi, 2000)   # eixo do tempo
x = np.sign(np.sin(t))                         # onda quadrada "exata"

N = 7                                          # ultima harmonica usada
xN = np.zeros_like(t)
for n in range(1, N + 1, 2):                   # so harmonicas impares
    bn = 4 / (n * np.pi)
    xN += bn * np.sin(n * t)

# Potencia: a onda quadrada tem potencia 1; cada harmonica leva bn^2/2
n = np.arange(1, N + 1, 2)
Pacum = np.cumsum((4 / (n * np.pi)) ** 2 / 2)
for k, p in zip(n, Pacum):
    print(f"ate n = {k}: {100 * p:5.1f} % da potencia")

plt.plot(t, x, "k", t, xN, lw=1.2)
plt.grid(True)
plt.xlabel("t")
plt.legend(["x(t)", f"soma ate n = {N}"])
plt.show()
