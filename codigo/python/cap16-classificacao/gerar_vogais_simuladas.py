"""Capitulo 16 -- gera o conjunto SIMULADO de vogais no plano F1 x F2.

60 pontos gaussianos por vogal em torno das medias de Peterson e Barney
(1952, vozes masculinas), cada vogal com a sua dispersao e correlacao.
Grava codigo/dados/vogais/vogais_simuladas.csv com as colunas
F1, F2 (Hz), vogal (1 = a, ..., 5 = u) e treino (1 = treino, 0 = teste),
75 % para treino. Rode a partir da raiz do repositorio.
No projeto, troque este arquivo pelo conjunto real.
"""
import numpy as np

nomes = "aeiou"
medias = np.array([[730, 1090], [530, 1840], [270, 2290], [570, 840], [300, 870]], float)
desvios = np.array([[80, 110], [60, 150], [35, 180], [60, 90], [45, 110]], float)
rhos = np.array([0.5, 0.2, 0.1, 0.6, 0.4])

rng = np.random.default_rng(16)
X, y = [], []
for k in range(5):
    s1, s2 = desvios[k]; r = rhos[k]
    C = np.array([[s1*s1, r*s1*s2], [r*s1*s2, s2*s2]])
    X.append(rng.multivariate_normal(medias[k], C, 60)); y += [k]*60
X = np.vstack(X); y = np.array(y)

# 75 % treino, 25 % teste, embaralhando dentro de cada vogal
treino = np.zeros(len(y), bool)
for k in range(5):
    idx = rng.permutation(np.where(y == k)[0]); treino[idx[:45]] = True

with open("codigo/dados/vogais/vogais_simuladas.csv", "w") as f:
    f.write("F1,F2,vogal,treino\n")
    for (a, b), k, t in zip(X, y, treino):
        f.write(f"{a:.0f},{b:.0f},{k+1},{int(t)}\n")
