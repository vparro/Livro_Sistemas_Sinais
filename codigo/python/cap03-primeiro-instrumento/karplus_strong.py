"""Karplus-Strong: uma corda feita de software.

y[n] = x[n] + (y[n-N] + y[n-N-1])/2, com x[n] um ruido curto de N amostras.
Gera um La4 (440 Hz) de 2 s e grava em la_ks.wav.
Uso: python karplus_strong.py [pasta_figuras]
"""
import sys
import wave
import numpy as np

fs = 44100
f0 = 440.0
N = int(round(fs / f0 - 0.5))        # atraso: o filtro de media soma meia amostra
dur = 2.0
L = int(dur * fs)

x = np.zeros(L)
s = 1.0                              # gerador de Park-Miller: mesmo ruido
for k in range(N):                   # em Octave e em Python
    s = (16807 * s) % 2147483647
    x[k] = 2 * s / 2147483647 - 1    # a "palhetada": ruido de N amostras

y = np.zeros(L)
for n in range(L):
    a = y[n - N] if n >= N else 0.0
    b = y[n - N - 1] if n >= N + 1 else 0.0
    y[n] = x[n] + 0.5 * (a + b)

f_real = fs / (N + 0.5)
# energia em janelas de 0,1 s: o decaimento
E = [np.sum(y[k:k + 4410] ** 2) for k in range(0, L, 4410)]
tau = -0.1 / np.log(np.sqrt(E[5] / E[4]))

def z(v):
    return np.round(v * 1e4) / 1e4 + 0.0

print('N = %d amostras de atraso, f0 = fs/(N+1/2) = %.2f Hz' % (N, f_real))
print('pico |y| = %.4f; energia em 0,4-0,5 s / 0,0-0,1 s = %.4f'
      % (z(np.max(np.abs(y))), z(E[4] / E[0])))
print('constante de tempo do envelope ~ %.3f s' % z(tau))

y16 = np.int16(np.round(32767 * 0.9 * y / np.max(np.abs(y))))
with wave.open('la_ks.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(fs)
    w.writeframes(y16.tobytes())

if len(sys.argv) > 1:
    p = sys.argv[1]
    k = np.arange(0, int(0.02 * fs))
    np.savetxt(p + '/ks_inicio.dat', np.c_[k / fs * 1000, y[k]], fmt='%.4f',
               header='t y', comments='')
    k2 = np.arange(0, L, 20)
    np.savetxt(p + '/ks_todo.dat', np.c_[k2 / fs, y[k2]], fmt='%.4f',
               header='t y', comments='')
    # espectro de 1 s de sinal (DFT direta via numpy)
    Y = np.abs(np.fft.rfft(y[:fs])) / fs
    fr = np.arange(len(Y))
    m = fr <= 3000
    np.savetxt(p + '/ks_espectro.dat', np.c_[fr[m], Y[m] / Y.max()], fmt='%.4f',
               header='f Y', comments='')
