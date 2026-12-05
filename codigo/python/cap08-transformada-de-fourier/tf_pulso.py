"""tf_pulso.py -- Capitulo 6, Transformada de Fourier.

Calcula numericamente a transformada de Fourier de um pulso de
amplitude A e largura tau, centrado em t = 0, e compara com a formula
analitica X(w) = A*tau*sinc(w*tau/(2*pi)).
"""
import numpy as np
import matplotlib.pyplot as plt

A, tau = 1.0, 0.5                          # pulso de 1 V por 0,5 s
t = np.linspace(-2, 2, 4001)               # tempo, com folga
x = A * (np.abs(t) < tau / 2)              # o pulso
w = np.linspace(-40, 40, 801)              # frequencias (rad/s)

# integral de definicao, uma frequencia por linha
X = np.trapezoid(x * np.exp(-1j * np.outer(w, t)), t, axis=1)
Xa = A * tau * np.sinc(w * tau / (2 * np.pi))   # np.sinc ja inclui o pi

print(f"maior diferenca entre numerico e analitico: {np.max(np.abs(X - Xa)):.1e}")
print(f"primeiro nulo em w = 2*pi/tau = {2 * np.pi / tau:.2f} rad/s")

plt.plot(w, X.real, w, Xa, "--")
plt.grid(True)
plt.xlabel("omega (rad/s)")
plt.legend(["numerico", "analitico"])
plt.show()
