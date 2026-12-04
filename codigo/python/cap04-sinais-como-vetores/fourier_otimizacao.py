"""Capitulo "Fourier como otimizacao" -- a serie de Fourier construida
como um problema de minimizacao, passo a passo (slides Base ortogonal).

Onda quadrada par g(t), periodo 2*pi: +1 em |t| < pi/2, -1 no resto.
1) Area1(c1) = int (g - c1 cos t)^2 dt: busca numerica e solucao analitica.
2) Residuos: c2 (cos 2t) e c3 (cos 3t), um de cada vez.
3) Por que n inteiro: f(n) = int cos(t) cos(nt) dt se anula para n inteiro != 1.
4) A paisagem do erro com duas variaveis: base ortogonal (cos t, cos 3t)
   e nao ortogonal (cos t, cos 1.5t); descida coordenada nas duas.
Com o argumento "figura", grava os .dat das figuras do livro.
"""
import sys
import numpy as np

N = 200000
t = -np.pi + (np.arange(N) + 0.5)*(2*np.pi/N)       # ponto medio
dt = 2*np.pi/N
g = np.where(np.abs(t) < np.pi/2, 1.0, -1.0)
integ = lambda y: np.sum(y)*dt
z = lambda x: round(float(x), 4) + 0.0                 # evita o "-0.0000"

# 1) um coeficiente: busca numerica numa grade e solucao analitica
cs = np.linspace(0, 2.5, 2501)
A1 = np.array([integ((g - c*np.cos(t))**2) for c in cs[::10]])
c_grade = cs[::10][np.argmin(A1)]
c1 = integ(g*np.cos(t))/integ(np.cos(t)**2)
E1 = integ((g - c1*np.cos(t))**2)
print(f"Busca na grade: c1 = {c_grade:.2f};  projecao: c1 = {c1:.4f} (4/pi = {4/np.pi:.4f})")
print(f"Area1(c1) = {E1:.4f}  (2*pi - 16/pi = {2*np.pi - 16/np.pi:.4f}), "
      f"{100*E1/integ(g**2):.1f} % da energia")

# 2) residuos, um termo de cada vez
e1 = g - c1*np.cos(t)
c2 = integ(e1*np.cos(2*t))/integ(np.cos(2*t)**2)
e2 = e1 - c2*np.cos(2*t)
c3 = integ(e2*np.cos(3*t))/integ(np.cos(3*t)**2)
e3 = e2 - c3*np.cos(3*t)
print(f"c2 = {z(c2):+.4f};  c3 = {c3:+.4f} (-c1/3 = {-c1/3:+.4f})")
print(f"Area3 = {integ(e3**2):.4f}, {100*integ(e3**2)/integ(g**2):.1f} % da energia")
ck = [integ(g*np.cos(k*t))/np.pi for k in range(1, 10)]
print("c1..c9 =", " ".join(f"{z(c):+.4f}" for c in ck))

# 3) por que inteiros
f = lambda n: integ(np.cos(t)*np.cos(n*t))
print("f(n) = int cos t cos nt dt:",
      ", ".join(f"f({n}) = {z(f(n)):+.4f}" for n in (1, 1.5, 2, 2.5, 3)))

# 4) paisagem com duas variaveis e descida coordenada (um coeficiente por vez)
def descida(x1, x2, passos=6):
    G = np.array([[integ(x1*x1), integ(x1*x2)], [integ(x1*x2), integ(x2*x2)]])
    b = np.array([integ(g*x1), integ(g*x2)])
    c = np.zeros(2); cam = [c.copy()]
    for k in range(passos):
        i = k % 2; j = 1 - i
        c[i] = (b[i] - G[i, j]*c[j])/G[i, i]               # minimiza so em c_i
        cam.append(c.copy())
    return G, b, np.array(cam), np.linalg.solve(G, b)

for nome, x2 in (("cos 3t", np.cos(3*t)), ("cos 1.5t", np.cos(1.5*t))):
    G, b, cam, ot = descida(np.cos(t), x2)
    print(f"Base (cos t, {nome}): <x1,x2> = {z(G[0,1]):+.4f}; otimo = ({ot[0]:+.4f}, {ot[1]:+.4f}); "
          "caminho c1,c2: " + " -> ".join(f"({a:+.2f},{b2:+.2f})" for a, b2 in cam[1:5]))

if len(sys.argv) > 1 and sys.argv[1] == "figura":
    d = "livro/capitulos/04-sinais-como-vetores/figuras/"
    for tag, x2 in (("ort", np.cos(3*t)), ("nao", np.cos(1.5*t))):
        G, b, cam, ot = descida(np.cos(t), x2, passos=12)
        Emin = integ(g*g) - b @ ot
        th = np.linspace(0, 2*np.pi, 121)
        w, V = np.linalg.eigh(G)
        with open(d + f"nivel_{tag}.dat", "w") as fh:
            fh.write(" ".join(f"x{k} y{k}" for k in range(4)) + "\n")
            for a in th:
                linha = []
                for lev in (0.1, 0.3, 0.6, 1.0):                    # E - Emin = lev
                    u = V @ (np.sqrt(lev/w)*np.array([np.cos(a), np.sin(a)]))
                    linha += [ot[0] + u[0], ot[1] + u[1]]
                fh.write(" ".join(f"{v:.4f}" for v in linha) + "\n")
        np.savetxt(d + f"caminho_{tag}.dat", cam, fmt="%.4f", header="c1 c2", comments="")
    nn = np.linspace(0, 6, 601)
    np.savetxt(d + "fn.dat", np.c_[nn, [f(n) for n in nn]], fmt="%.4f",
               header="n f", comments="")
