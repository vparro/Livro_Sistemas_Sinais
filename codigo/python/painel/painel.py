"""Painel-assinatura: o mesmo sistema em seis vistas.

Dado H(s) = num(s)/den(s) (polos distintos), calcula
  h(t)       resposta ao impulso (soma de residuos)
  |H(jw)|    resposta em frequencia
  polos/zeros no plano s
  H(z)       por invariancia ao impulso, h[n] = T h(nT)
e escreve os dados do painel numa pasta de figuras.

Uso: python painel.py rc|rlc|rlc1hz [pasta]
"""
import sys
import numpy as np

CASOS = {
    # nome: (num, den, T, tmax, wmax)
    'rc':     ([1.0], [1.0, 1.0], 0.5, 8.0, 4.0),
    'rlc':    ([1.0], [1.0, 1.0, 1.0], 0.5, 14.0, 3.0),
    'rlc1hz': ([39.48], [1.0, 0.6283, 39.48], 0.05, 12.0, 12.0),
}


def z(x):
    return np.round(x * 1e4) / 1e4 + 0.0


def painel(num, den, T, tmax, wmax):
    num = np.array(num, float)
    den = np.array(den, float)
    p = np.roots(den)
    dden = np.polyder(den)
    r = np.polyval(num, p) / np.polyval(dden, p)
    zs = np.roots(num) if len(num) > 1 else np.array([])
    t = np.linspace(0, tmax, 401)
    h = np.real(sum(rk * np.exp(pk * t) for rk, pk in zip(r, p)))
    w = np.linspace(0, wmax, 401)
    H = np.polyval(num, 1j * w) / np.polyval(den, 1j * w)
    pz = np.exp(p * T)
    # numerador de H(z) = T sum r_k z prod_{j!=k}(z - pz_j)
    nz = np.zeros(len(p) + 1, complex)
    for k in range(len(p)):
        termo = np.array([1.0 + 0j, 0.0])
        for j in range(len(p)):
            if j != k:
                termo = np.convolve(termo, [1.0, -pz[j]])
        nz = nz + T * r[k] * np.concatenate([np.zeros(len(nz) - len(termo)), termo])
    nz = np.real(nz)
    nz = nz[np.argmax(np.abs(nz) > 1e-12):]
    zz = np.roots(nz) if len(nz) > 1 else np.array([])
    n = np.arange(0, int(np.floor(tmax / T)) + 1)
    hn = T * np.real(sum(rk * np.exp(pk * n * T) for rk, pk in zip(r, p)))
    dz = np.real(np.poly(pz))
    return dict(p=p, r=r, zs=zs, t=t, h=h, w=w, H=H, pz=pz, zz=zz,
                nz=nz, dz=dz, n=n, hn=hn)


def coords(v):
    return ' '.join('(%.4f,%.4f)' % (z(np.real(x)), z(np.imag(x))) for x in v)


def main():
    caso = sys.argv[1] if len(sys.argv) > 1 else 'rlc'
    num, den, T, tmax, wmax = CASOS[caso]
    d = painel(num, den, T, tmax, wmax)
    wf = np.linspace(0, wmax, 30001)
    Hf = np.abs(np.polyval(num, 1j * wf) / np.polyval(den, 1j * wf))
    i = np.argmax(Hf)
    print('Caso %s, T = %.4g s' % (caso, T))
    print('polos s: ' + coords(d['p']))
    print('residuos: ' + coords(d['r']))
    print('pico |H| = %.4f em w = %.4f rad/s' % (z(Hf[i]), z(wf[i])))
    print('polos z: ' + coords(d['pz']) + '  |z| = %.4f' % z(abs(d['pz'][0])))
    print('zeros z: ' + coords(d['zz']))
    print('H(z) num: ' + ' '.join('%+.4f' % z(c) for c in d['nz']))
    print('H(z) den: ' + ' '.join('%+.4f' % z(c) for c in d['dz']))
    print('h[0..4] = ' + ' '.join('%+.4f' % z(c) for c in d['hn'][:5]))
    if len(sys.argv) > 2:
        pasta = sys.argv[2]
        np.savetxt(pasta + '/ht.dat', np.c_[d['t'], d['h']], fmt='%.5f',
                   header='t h', comments='')
        np.savetxt(pasta + '/mag.dat', np.c_[d['w'], np.abs(d['H'])], fmt='%.5f',
                   header='w m', comments='')
        np.savetxt(pasta + '/hn.dat', np.c_[d['n'] * T, d['hn'] / T], fmt='%.5f',
                   header='t h', comments='')


if __name__ == '__main__':
    main()
