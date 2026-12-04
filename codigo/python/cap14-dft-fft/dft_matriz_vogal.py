"""Capitulo 11 -- DFT pela matriz, FFT e o espectro da vogal.

1) Monta a matriz W_N (W = e^{-j 2 pi / N}) e confere X = W x contra np.fft.fft.
2) Exemplos com N = 4: [1 1 1 1] -> [4 0 0 0]; [1 0 -1 0] -> [0 2 0 2].
3) Conta as multiplicacoes: N^2 (matriz) contra (N/2) log2 N (FFT).
4) Espectro da vogal "a" sintetica (pitch 130 Hz, G(s) do Capitulo 8):
   harmonicas a cada 130 Hz, com o envelope de G(s) e pico perto de 730 Hz.
   Grava a altura de cada harmonica, em dB, para a figura do livro.
"""
import numpy as np

def matriz_dft(N):
    n = np.arange(N)
    return np.exp(-2j*np.pi*np.outer(n, n)/N)

W4 = matriz_dft(4)
print(np.round(W4).astype(complex))
for x in ([1, 1, 1, 1], [1, 0, -1, 0]):
    X = W4 @ np.array(x, float)
    print(x, "->", np.round(X.real, 3), " fft igual:", np.allclose(X, np.fft.fft(x)))

for N in (1024, 2**16, 2**20):
    print(f"N = {N}: matriz {N**2:.3g} mult., FFT {N/2*np.log2(N):.3g} mult.")

fs, dur = 44100, 1.0
t = np.arange(int(fs*dur))/fs
sigma, wd = 575.0, 4587.0
g = np.exp(-sigma*t)*np.sin(wd*t)
pulsos = np.zeros_like(t); pulsos[(np.arange(0, dur, 1/130)*fs).astype(int)] = 1.0
vogal = np.convolve(pulsos, g)[:len(t)]
X = np.abs(np.fft.rfft(vogal*np.hanning(len(vogal))))
f = np.fft.rfftfreq(len(vogal), 1/fs)
print(f"resolucao: {fs/len(vogal):.2f} Hz; harmonica mais forte em {f[np.argmax(X)]:.0f} Hz")
# altura de cada harmonica (pico em +/- 5 Hz de k*130 Hz), em dB
picos = []
for k in range(1, 24):
    i = np.argmin(np.abs(f - 130*k))
    picos.append((130*k, X[i-5:i+6].max()))
ref = max(p for _, p in picos)
with open("espectro_vogal.dat", "w") as arq:
    arq.write("f dB\n")
    for fk, p in picos:
        arq.write(f"{fk} {20*np.log10(p/ref):.2f}\n")
