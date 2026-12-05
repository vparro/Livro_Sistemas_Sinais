"""Capitulo 16 -- Classificando sinais: vogais no plano F1 x F2.

Le o conjunto SIMULADO de codigo/dados/vogais/vogais_simuladas.csv
(gerar_vogais_simuladas.py): 45 pontos de treino e 15 de teste por vogal.
Rode a partir da raiz do repositorio. No projeto, use o conjunto real.
1) Estima a media e a covariancia de cada vogal no treino.
2) Classificadores: distancia euclidiana ao centro de cada vogal e
   distancia de Mahalanobis (com a covariancia de cada vogal).
3) Matriz de confusao, acuracia, precisao, revocacao e F1.
Com o argumento "figura", grava os pontos de treino e as elipses (2 desvios)
em figuras/vogais.dat e figuras/elipses.dat para o pgfplots.
"""
import sys
import numpy as np

nomes = "aeiou"
D = np.loadtxt("codigo/dados/vogais/vogais_simuladas.csv", delimiter=",", skiprows=1)
X, y, treino = D[:, :2], D[:, 2].astype(int) - 1, D[:, 3] == 1
Xtr, ytr, Xte, yte = X[treino], y[treino], X[~treino], y[~treino]

mu = np.array([Xtr[ytr == k].mean(axis=0) for k in range(5)])
Sig = np.array([np.cov(Xtr[ytr == k].T) for k in range(5)])
Sinv = np.linalg.inv(Sig)

def classificar(P, metrica):
    d = np.zeros((len(P), 5))
    for k in range(5):
        D = P - mu[k]
        d[:, k] = (np.sqrt(np.sum(D*D, axis=1)) if metrica == "euclidiana"
                   else np.sqrt(np.einsum("ni,ij,nj->n", D, Sinv[k], D)))
    return np.argmin(d, axis=1)

def relatorio(nome, yv, yp):
    M = np.zeros((5, 5), int)
    for a, b in zip(yv, yp): M[a, b] += 1
    print(f"\n{nome}: acuracia = {100*np.trace(M)/M.sum():.1f} %")
    print("      " + "    ".join(nomes) + "   prec  revoc  F1")
    for k in range(5):
        P = M[k, k]/max(M[:, k].sum(), 1); R = M[k, k]/M[k].sum()
        F = 2*P*R/(P + R) if P + R > 0 else 0
        print(f"  /{nomes[k]}/ " + " ".join(f"{v:4d}" for v in M[k]) +
              f"   {P:.2f}   {R:.2f}  {F:.2f}")

print("Medias de treino (Hz):")
for k in range(5):
    print(f"  /{nomes[k]}/: F1 = {mu[k,0]:5.0f}, F2 = {mu[k,1]:5.0f}")
relatorio("Euclidiana", yte, classificar(Xte, "euclidiana"))
relatorio("Mahalanobis", yte, classificar(Xte, "mahalanobis"))

# Os formantes estimados no Capitulo 15 (LPC) sao reconhecidos?
lpc = np.array([[756, 1098], [565, 1857], [334, 2301], [590, 872], [363, 887]], float)
print("\nFormantes do Cap. 15 -> Mahalanobis:",
      " ".join(nomes[k] for k in classificar(lpc, "mahalanobis")))

# Um ponto entre /o/ e /u/: as duas distancias discordam
P = np.array([[430, 860]])
print("Ponto (430, 860) Hz: euclidiana ->", nomes[classificar(P, "euclidiana")[0]],
      "; Mahalanobis ->", nomes[classificar(P, "mahalanobis")[0]])
for k in (3, 4):
    D = P[0] - mu[k]
    print(f"  /{nomes[k]}/: d_E = {np.linalg.norm(D):.0f} Hz, d_M = {np.sqrt(D @ Sinv[k] @ D):.2f}")

# Suavizacao temporal: os 75 pontos de teste, em ordem, fazem as vezes de 75
# janelas de uma gravacao "a...e...i...o...u..."; cada janela recebe a vogal
# mais votada entre ela e as duas vizinhas de cada lado (5 janelas).
yp = classificar(Xte, "euclidiana")
ys = np.array([np.bincount(yp[max(0, n-2):n+3], minlength=5).argmax()
               for n in range(len(yp))])
print("\nSequencia por janela (euclidiana):", "".join(nomes[k] for k in yp))
print("Depois da suavizacao (5 janelas):  ", "".join(nomes[k] for k in ys))
print(f"Erros: {np.sum(yp != yte)} -> {np.sum(ys != yte)} de {len(yte)}")

if len(sys.argv) > 1 and sys.argv[1] == "figura":
    with open("livro/capitulos/19-classificacao/figuras/vogais.dat", "w") as f:
        f.write("F1 F2 k\n")
        for (a, b), k in zip(Xtr, ytr): f.write(f"{a:.0f} {b:.0f} {k}\n")
    t = np.linspace(0, 2*np.pi, 73)
    with open("livro/capitulos/19-classificacao/figuras/elipses.dat", "w") as f:
        f.write(" ".join(f"x{k} y{k}" for k in range(5)) + "\n")
        L = [np.linalg.cholesky(Sig[k]) for k in range(5)]
        for th in t:
            u = 2*np.array([np.cos(th), np.sin(th)])
            f.write(" ".join(f"{(mu[k] + L[k] @ u)[0]:.0f} {(mu[k] + L[k] @ u)[1]:.0f}"
                             for k in range(5)) + "\n")
