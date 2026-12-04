"""Dados sintéticos das figuras dos estudos de caso (caps. 5, 7 e 14).

Gera: cap05 psf.dat, cap07 cosinor.dat, cap14 transito.dat.
Ruído determinístico (Park-Miller + Box-Muller) para que as figuras
sejam reproduzíveis. Uso: python casos.py <pasta livro/capitulos>
"""
import sys, math
import numpy as np

s = 12345
def unif():
    global s
    s = (16807*s) % 2147483647
    return s/2147483647.0
def gauss():
    u1, u2 = unif(), unif()
    return math.sqrt(-2*math.log(u1))*math.cos(2*math.pi*u2)

base = sys.argv[1] if len(sys.argv) > 1 else '.'

# --- PSF: retângulo (estrela desfocada) convoluído com gaussiana -------
r = np.arange(0, 30.01, 0.1)
rect = ((r >= 9.5) & (r <= 20.5)).astype(float)
g = np.exp(-0.5*(np.arange(-40, 41)*0.1/0.7)**2); g = g/g.sum()
modelo = np.convolve(rect, g, mode='same')
with open(base+'/05-convolucao/figuras/psf.dat', 'w') as f:
    f.write('r modelo\n')
    for a, b in zip(r, modelo): f.write('%.1f %.4f\n' % (a, b))
with open(base+'/05-convolucao/figuras/psfmed.dat', 'w') as f:
    f.write('r med\n')
    for k in range(0, 31):
        m = modelo[int(round(k*10))]
        f.write('%d %.4f\n' % (k, m + (0.04*gauss() if m > 0.5 else 0.0)))

# --- Cosinor: atividade ao longo de 24 h e ajuste por mínimos quadrados -
t = np.arange(12.0, 36.0, 0.25)          # 12h do dia 1 às 12h do dia 2
M, A, phi = 50.0, 35.0, 19.0             # mesor, amplitude, acrofase (h)
y = np.array([M + A*math.cos(2*math.pi*(tk-phi)/24) + 12*gauss() for tk in t])
y = np.maximum(0, np.round(y/5)*5)        # contagens em degraus
X = np.column_stack([np.ones_like(t), np.cos(2*math.pi*t/24), np.sin(2*math.pi*t/24)])
c = np.linalg.lstsq(X, y, rcond=None)[0]
Mf = c[0]; Af = math.hypot(c[1], c[2]); phif = (math.atan2(c[2], c[1])*24/(2*math.pi)) % 24
print('cosinor: mesor %.1f, amplitude %.1f, acrofase %.2f h' % (Mf, Af, phif))
with open(base+'/07-serie-de-fourier/figuras/cosinor.dat', 'w') as f:
    f.write('t y ajuste\n')
    for tk, yk in zip(t, y):
        f.write('%.2f %.1f %.2f\n' % (tk, yk, Mf + Af*math.cos(2*math.pi*(tk-phif)/24)))
with open(base+'/07-serie-de-fourier/figuras/cosinor_par.tex', 'w') as f:
    f.write('\\def\\cosM{%.1f}\\def\\cosA{%.1f}\\def\\cosP{%.2f}\n' % (Mf, Af, phif))

# --- Trânsito: queda de brilho com escurecimento de bordo -------------
def transito(p, d=0.016, a=0.0017, b=0.0003, u=0.6):
    x = abs(p)
    if x >= a: return 1.0
    prof = min(1.0, (a - x)/b)                     # entrada e saída
    rr = min(1.0, x/(a - b))
    return 1.0 - d*prof*(1 - u*(1 - math.sqrt(max(0.0, 1 - rr*rr))))/(1 - u/3)
with open(base+'/14-dft-fft/figuras/transito.dat', 'w') as f:
    f.write('p fluxo modelo resid\n')
    for p in np.arange(-0.005, 0.00501, 0.00001):
        mo = transito(p); fl = mo + 0.0018*gauss()
        f.write('%.5f %.5f %.5f %.5f\n' % (p, fl, mo, fl - mo))
