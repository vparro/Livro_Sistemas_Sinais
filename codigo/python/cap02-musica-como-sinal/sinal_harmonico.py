"""Capitulo 1 -- A musica como sinal.

1) Sintetiza um La de 440 Hz, x(t) = A cos(2 pi f t + phi), e grava em .wav.
2) Calcula a potencia media pelas amostras e compara com A^2/2.
3) Gera as 12 notas da escala cromatica a partir de 440 Hz.
4) Gera um passeio aleatorio (movimento browniano discreto).
"""
import numpy as np
from scipy.io import wavfile

fs = 44100
t = np.arange(0, 2.0, 1/fs)                 # dois segundos
A, f, phi = 0.5, 440.0, np.pi/4
x = A*np.cos(2*np.pi*f*t + phi)
wavfile.write("la_440.wav", fs, np.int16(x*32767))
print(f"{len(x)} amostras; potencia media = {np.mean(x**2):.4f}, A^2/2 = {A**2/2:.4f}")

notas = ["La", "La#", "Si", "Do", "Do#", "Re", "Re#", "Mi", "Fa", "Fa#", "Sol", "Sol#"]
for n, nome in enumerate(notas):
    print(f"{nome:4s} {440*2**(n/12):7.2f} Hz")

rng = np.random.default_rng(1)
passos = rng.choice([-1.0, 1.0], size=1000)  # cada passo: +1 ou -1
w = np.cumsum(passos)                        # posicao = soma dos passos
print(f"passeio aleatorio: posicao final {w[-1]:.0f}, desvio esperado sqrt(N) = {np.sqrt(1000):.1f}")
