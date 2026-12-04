"""Capitulo 2 -- Sistemas: o computador como simulador.

1) RC (RC = 1 s) com entrada degrau, pelo metodo de Euler, comparado com
   a solucao exata y = 1 - e^{-t}.
2) Tanque de nivel nao linear A h' = K1 u - K2 sqrt(h), partindo vazio,
   com u = 2,24 V: o nivel converge para cerca de 5 m.
3) Teste de linearidade: dobrar u dobra o nivel final? (Nao: o tanque nao e linear.)
"""
import numpy as np

def rc_euler(T, tf=5.0, RC=1.0):
    n = int(round(tf/T)); y = np.zeros(n + 1)
    for k in range(n):
        y[k+1] = y[k] + T/RC*(1.0 - y[k])       # entrada degrau x = 1
    return np.arange(n + 1)*T, y

for T in (0.5, 0.1, 0.01):
    t, y = rc_euler(T)
    print(f"Euler T = {T:4.2f} s: erro max = {np.max(np.abs(y - (1 - np.exp(-t)))):.4f}")

def tanque(u, A=1.0, K1=1.0, K2=1.0, T=0.01, tf=200.0):
    h = 0.0
    for _ in range(int(tf/T)):
        h = max(h + T/A*(K1*u - K2*np.sqrt(h)), 0.0)
    return h

h1, h2 = tanque(2.24), tanque(4.48)
print(f"tanque: u = 2,24 V -> h = {h1:.2f} m; u = 4,48 V -> h = {h2:.2f} m (razao {h2/h1:.1f})")
