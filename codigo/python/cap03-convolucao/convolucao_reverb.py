"""Capitulo 3 -- Convolucao e reverberacao.

1) Convolucao discreta pela definicao (laco duplo) comparada com np.convolve.
2) Uma "sala" sintetica: resposta ao impulso h[n] = ruido com envelope
   que decai 60 dB em 1,2 s (RT60). A vogal "a" do Capitulo 8 e convoluida
   com a sala e gravada em .wav.
"""
import numpy as np
from scipy.io import wavfile

def convolucao(x, h):
    y = np.zeros(len(x) + len(h) - 1)
    for n in range(len(y)):
        for k in range(len(x)):
            if 0 <= n - k < len(h):
                y[n] += x[k]*h[n - k]
    return y

x = np.array([1.0, 2.0, 1.0]); h = np.array([1.0, 0.5])
print("laco:", convolucao(x, h), " convolve:", np.convolve(x, h))

fs = 44100
t = np.arange(0, 1.0, 1/fs)
# vogal "a" sintetica (Capitulo 8): pulsos a 130 Hz excitando G(s)
sigma, wd = 575.0, 4587.0
g = np.exp(-sigma*t)*np.sin(wd*t)
pulsos = np.zeros_like(t); pulsos[(np.arange(0, 1.0, 1/130)*fs).astype(int)] = 1.0
vogal = np.convolve(pulsos, g)[:len(t)]

rng = np.random.default_rng(7)
RT60 = 1.2
tr = np.arange(0, 1.5, 1/fs)
sala = rng.standard_normal(len(tr))*10**(-3*tr/RT60)   # -60 dB em RT60
sala[0] = 20.0                                          # som direto

molhada = np.convolve(vogal, sala)
molhada /= np.max(np.abs(molhada))
wavfile.write("vogal_na_sala.wav", fs, np.int16(0.8*molhada*32767))
print(f"vogal: {len(vogal)} amostras; sala: {len(sala)}; saida: {len(molhada)} = soma - 1")
