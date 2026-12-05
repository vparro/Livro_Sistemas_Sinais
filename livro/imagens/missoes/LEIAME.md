# Seleção de imagens das missões para o livro

Levantamento de 04/12/2026. Os créditos e as licenças foram conferidos na página de cada imagem.

## Regras por instituição

| Fonte | Licença | Livro didático | Se o livro for vendido | Crédito |
|---|---|---|---|---|
| ESA (imagens com "ESA Standard Licence") | termos da ESA | permitido sem pedir autorização | os termos não dizem; pedir confirmação a spaceinimages@esa.int | "ESA" mais o fotógrafo, se houver |
| ESA (imagens com CC BY-SA 3.0 IGO) | Creative Commons | permitido | permitido, com a mesma licença | conforme a licença |
| ESO | CC BY 4.0 | permitido | permitido; editoras de livros são citadas | crédito completo, sem alterar, na mesma página ou na página oposta |
| NASA / JPL | domínio público nos EUA | permitido, cita textbooks | permitido, sem sugerir endosso e sem o logo | "NASA" ou "NASA/JPL-Caltech" |
| GMTO (via EurekAlert) | conteúdo original | "For news and educational use only" | pedir autorização à GMTO | crédito do autor e GMTO |
| CNES | depende da imagem | pedir | pedir | |

## Seleção por projeto e capítulo

| # | Projeto | Capítulo | Imagem | Crédito / licença | Link |
|---|---|---|---|---|---|
| 1 | CoRoT | 14 (DFT) e 19 | Concepção artística do satélite CoRoT | CNES – D. Ducros / ESA Standard Licence | https://www.esa.int/ESA_Multimedia/Images/2006/11/Artist_s_impression_of_COROT2 |
| 1 | CoRoT | 14 | Curva de luz com o trânsito de CoRoT-7b. Recomendo refazer a figura com dados públicos do arquivo CoRoT, porque o crédito é "courtesy of A. Léger et al." | — | https://sci.esa.int/web/corot/-/44129-light-curve-revealing-transit-of-corot-7b |
| 2 | PLATO | 3 e 11 | As 26 câmeras vistas de cima, o "olho de inseto" | ESA / ESA Standard Licence | https://www.esa.int/ESA_Multimedia/Images/2026/04/Close-up_of_Plato_s_cameras |
| 2 | PLATO | 11 (ressonância, ensaio de vibração) | Plato no shaker QUAD, mais o vídeo "Plato passes vibe check" (2026) | ESA | https://www.esa.int/ESA_Multimedia/Images/2023/06/Plato_on_the_QUAD_shaker |
| 2 | PLATO | 3 | Espaçonave completa na sala limpa | ESA – SJM Photography / ESA Standard Licence | https://www.esa.int/ESA_Multimedia/Images/2025/10/Plato_s_spacecraft_is_complete |
| 3 | GMT | 6 (PINNs) e 17 | Renderização noturna do telescópio | Damien Jemison, GMTO / uso educacional | https://www.eurekalert.org/multimedia/1077588 |
| 5 | EnVision | 4 (gêmeo digital) | Vênus: Mariner 10 e mapa de radar da Magellan | ESA/Paris Observatory/VR2Planets; NASA/JPL-Caltech/USGS / ESA Standard Licence | https://esa.int/ESA_Multimedia/Images/2021/06/Envision_Understanding_why_Earth_s_closest_neighbour_is_so_different |
| 6 | VERITAS | 15 (emulação) | Página da missão no JPL, com imagens de domínio público. Falta escolher a imagem. | NASA/JPL-Caltech | https://www.jpl.nasa.gov/missions/veritas |
| 7 | ANDES / ELT | 8 (espectrógrafo) | ANDES, concepção artística | ESO / CC BY 4.0 | https://eso.org/public/images/HIRES-1 |
| 7 | ELT | 8 | ELT em construção, vista de drone (2023) | ESO / CC BY 4.0 | https://eso.org/public/images/eso2310c |

## Projetos sem foto de missão

- **Acidentes (4):** figuras próprias, como a curva de risco por hora e o recurrence plot da actigrafia.
- **Oncologia, sobrevida e sistema de saúde (8, 9, 10):** diagramas próprios, como o fluxo de pacientes e a sobrevida como resposta ao impulso.
- **Fotos do laboratório:** SimuCam, equipe e bancada. As fotos do próprio grupo têm a vantagem de não depender de licença, desde que o autor tenha autorização das pessoas que aparecem.

## Arquivos esperados nesta pasta

Ao colocar o arquivo aqui com o nome abaixo, o livro troca o quadro reservado pela imagem.

| Arquivo | Capítulo | Página de origem |
|---|---|---|
| plato_cameras.jpg | 3 | https://www.esa.int/ESA_Multimedia/Images/2026/04/Close-up_of_Plato_s_cameras |
| envision_venus.jpg | 4 | https://esa.int/ESA_Multimedia/Images/2021/06/Envision_Understanding_why_Earth_s_closest_neighbour_is_so_different |
| gmt.jpg | 6 | https://www.eurekalert.org/multimedia/1077588 |
| andes.jpg | 8 | https://eso.org/public/images/HIRES-1 (arquivo grande: https://cdn.eso.org/images/large/HIRES-1.jpg) |
| plato_shaker.jpg | 11 | https://www.esa.int/ESA_Multimedia/Images/2023/06/Plato_on_the_QUAD_shaker |
| corot.jpg | 14 | foto de integração do CoRoT enviada pelo autor; crédito e licença a confirmar (Wikimedia Commons) |

## Segundo lote (enviado pelo autor)

| arquivo | cap. | origem e licença |
|---|---|---|
| corot_saa.jpg | 2 | mapa de impactos de partículas a bordo do CoRoT (Anomalia do Atlântico Sul); original de baixa resolução, ampliado 4×; crédito: Leonardo Peinheiro da Silva |
| veritas.jpg | 4 | concepção artística da VERITAS, NASA/JPL-Caltech (domínio público) |
| ccd_plato.jpg | 12 | detector CCD do PLATO na mesa óptica; crédito a confirmar |
| gmt_celula.jpg | 17 | espelho do GMT na célula de suporte; GMTO Corporation (uso educacional) |

Os gráficos de PSF (cap. 5), cosinor (cap. 7) e trânsito (cap. 14) foram
redesenhados com dados sintéticos: `codigo/python/figuras/casos.py`.
