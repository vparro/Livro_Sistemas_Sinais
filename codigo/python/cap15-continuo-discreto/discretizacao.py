"""Capitulo 12 -- Do continuo ao discreto: Euler, Tustin e invariancia.

1) Polos de 1/(s^2+3s+2) com T = 0,1 s: z = e^{pT}.
2) RC passa-baixas (tau = 1 ms) a fs = 8 kHz pelos tres metodos:
   coeficientes e ganho em 1 kHz comparados com o continuo.
3) Oscilador de 100 Hz a fs = 4 kHz: Euler diverge, Tustin desafina
   um pouco, a equivalencia de polos acerta a frequencia.
"""
import numpy as np

T = 0.1
print("polos de 1/(s^2+3s+2), T = 0,1:", np.round(np.exp(np.array([-1.0, -2.0])*T), 4))

# 2) RC: H(s) = 1/(tau s + 1)
tau, fs = 1e-3, 8000.0; T = 1/fs
f = 1000.0; w = 2*np.pi*f; z = np.exp(1j*w*T)
H_cont = 1/(1j*w*tau + 1)
a = T/tau
H_euler = a*z**-1/(1 - (1 - a)*z**-1)                 # s ~ (z-1)/T
k = 2*tau/T                                            # s ~ (2/T)(z-1)/(z+1)
H_tustin = (1 + z**-1)/((1 + k) + (1 - k)*z**-1)
p = np.exp(-T/tau)
H_inv = a/(1 - p*z**-1)                                # g[n] = T h(nT)
for nome, H in (("continuo", H_cont), ("Euler", H_euler), ("Tustin", H_tustin), ("invariancia", H_inv)):
    print(f"RC em 1 kHz, {nome:11s}: |H| = {abs(H):.4f}")
print(f"Euler: y[n] = {1-a:.4f} y[n-1] + {a:.4f} x[n-1]")
print(f"Tustin: y[n] = {(k-1)/(k+1):.4f} y[n-1] + {1/(1+k):.4f} (x[n] + x[n-1])")
print(f"invariancia: y[n] = {p:.4f} y[n-1] + {a:.4f} x[n]")

# 3) oscilador 100 Hz, fs = 4 kHz: H(s) = w0/(s^2 + w0^2)
f0, fs = 100.0, 4000.0; T = 1/fs; w0 = 2*np.pi*f0
z_euler = 1 + 1j*w0*T                                  # polo s = j w0 por Euler
Om_tustin = 2*np.arctan(w0*T/2)
print(f"Euler: |z| = {abs(z_euler):.5f}; em 1 s a amplitude multiplica por {abs(z_euler)**fs:.2e}")
print(f"Tustin: |z| = 1, f = {Om_tustin/(2*np.pi)*fs:.2f} Hz")
print(f"polos equivalentes: z = e^(+-j w0 T), f = {w0*T/(2*np.pi)*fs:.2f} Hz")
print(f"oscilador de 1 Hz com T = 0,1 s por Tustin: f = {2*np.arctan(2*np.pi*0.05)/(2*np.pi*0.1):.3f} Hz")
