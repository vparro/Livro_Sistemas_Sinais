"""cdma_dois_usuarios.py -- Capitulo 4, Sinais como vetores.

Dois usuarios transmitem ao mesmo tempo, na mesma frequencia, cada um
com um codigo de 8 chips ortogonal ao do outro. O receptor separa os
dois projetando o sinal recebido em cada codigo.
"""
import numpy as np

w1 = np.array([1, -1, 1, -1, 1, -1, 1, -1])   # codigo do usuario 1
w2 = np.array([1, 1, -1, -1, 1, 1, -1, -1])   # codigo do usuario 2
print("produto escalar w1.w2 =", w1 @ w2, "(ortogonais)")

bits1 = np.array([1, 0, 1, 1])                # mensagem do usuario 1
bits2 = np.array([0, 0, 1, 0])                # mensagem do usuario 2
s1, s2 = 2 * bits1 - 1, 2 * bits2 - 1         # 1 -> +1, 0 -> -1

tx = np.kron(s1, w1) + np.kron(s2, w2)        # os dois somados no ar
rx = tx + 0.8 * np.random.randn(tx.size)      # canal com ruido

R = rx.reshape(-1, 8)                         # uma linha por bit
c1 = R @ w1 / (w1 @ w1)                       # projecao em cada codigo
c2 = R @ w2 / (w2 @ w2)
print("usuario 1: c =", np.round(c1, 2), "-> bits", (c1 > 0).astype(int))
print("usuario 2: c =", np.round(c2, 2), "-> bits", (c2 > 0).astype(int))
