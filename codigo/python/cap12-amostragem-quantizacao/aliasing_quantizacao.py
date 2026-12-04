"""Capitulo 9 -- Amostragem e quantizacao.

1) A mangueira filmada a 24 quadros por segundo: senoides de 23, 24 e 25 Hz
   amostradas a fs = 24 Hz parecem ter -1, 0 e +1 Hz.
2) Quantizacao de uma senoide de amplitude maxima com b bits:
   a relacao sinal-ruido medida se aproxima de 6,02 b + 1,76 dB.
"""
import numpy as np

fs = 24.0
k = np.arange(48)                       # dois segundos de "video"
for f in (23.0, 24.0, 25.0):
    x = np.sin(2*np.pi*f*k/fs)
    f_ap = f - fs*np.round(f/fs)        # frequencia aparente em [-fs/2, fs/2]
    y = np.sin(2*np.pi*f_ap*k/fs)
    print(f"f = {f:.0f} Hz -> aparente {f_ap:+.0f} Hz, "
          f"mesmas amostras: {np.allclose(x, y)}")

t = np.arange(100000)/44100.0
x = np.sin(2*np.pi*440*t)               # La 440 Hz em escala cheia
for b in (3, 8, 16):
    delta = 2.0/2**b                     # faixa de -1 a 1 dividida em 2^b niveis
    xq = np.clip(delta*(np.floor(x/delta) + 0.5), -1, 1)
    snr = 10*np.log10(np.mean(x**2)/np.mean((x - xq)**2))
    print(f"b = {b:2d} bits: SNR medida {snr:5.1f} dB, teoria {6.02*b + 1.76:5.1f} dB")
