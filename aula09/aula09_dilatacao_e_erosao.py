

import os

import cv2
import numpy
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))



imagem = cv2.imread('desenho.jpg')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        imagemCinza[i][j] = imagem[i][j].sum() // 3

imagemPretaBranca = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

for i in range(imagemCinza.shape[0]):
    for j in range(imagemCinza.shape[1]):
        if imagemCinza[i][j] >= 200:
            imagemPretaBranca[i][j] = 255

cv2.imshow("Imagem Original", imagem)
cv2.imshow("Preta e Branca", imagemPretaBranca)
cv2.waitKey(0)

NUMERO_PASSOS = 3

elementoEstruturante = [[255, 255, 255], [255, 255, 255], [255, 255, 255]]

imagemAtual = imagemPretaBranca.copy()

for n in range(NUMERO_PASSOS):
    imagemBorda = numpy.full((imagemAtual.shape[0] + 2, imagemAtual.shape[1] + 2), 255, dtype=numpy.uint8)
    imagemResultado = numpy.zeros(imagemAtual.shape, dtype=numpy.uint8)

    for i in range(imagemAtual.shape[0]):
        for j in range(imagemAtual.shape[1]):
            imagemBorda[i + 1][j + 1] = imagemAtual[i][j]

    for i in range(imagemAtual.shape[0]):
        for j in range(imagemAtual.shape[1]):
            resultado = 255
            for k in range(3):
                for l in range(3):
                    if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] != 255:
                        resultado = 0
            imagemResultado[i][j] = resultado

    imagemAtual = imagemResultado.copy()
    cv2.imshow("Dilatacao", imagemResultado)
    cv2.waitKey(0)


# imagem = cv2.imread('imagem.png')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
# histograma = 256*[0]
# pixel = list(range(256))

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         corPixel = imagem[i][j].sum() // 3
#         imagemCinza[i][j] = corPixel
#         histograma[corPixel] += 1

# imagemPretaBranca = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         if imagemCinza[i][j] >= 244:
#             imagemPretaBranca[i][j] = 255

# cv2.imshow("Imagem Original", imagem)
# cv2.imshow("Imagem Tons de Cinza", imagemCinza)
# cv2.imshow("Imagem Preta e Branca", imagemPretaBranca)
# cv2.waitKey(0)

# plt.xlabel('Pixel')
# plt.ylabel('Quantidade')
# plt.title('Histograma da Imagem')
# plt.bar(pixel, histograma, color='blue')
# plt.show()

# NUMERO_PASSOS = 2

# elementoEstruturante = [[255, 255, 255], [255, 255, 255], [255, 255, 255]]

# imagemAtual = imagemPretaBranca.copy()

# for n in range(NUMERO_PASSOS):
#     imagemBorda = numpy.full((imagemAtual.shape[0] + 2, imagemAtual.shape[1] + 2), 255, dtype=numpy.uint8)
#     imagemErosao = numpy.zeros(imagemAtual.shape, dtype=numpy.uint8)

#     for i in range(imagemAtual.shape[0]):
#         for j in range(imagemAtual.shape[1]):
#             imagemBorda[i + 1][j + 1] = imagemAtual[i][j]

#     for i in range(imagemAtual.shape[0]):
#         for j in range(imagemAtual.shape[1]):
#             resultado = 0
#             for k in range(3):
#                 for l in range(3):
#                     if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] == 255:
#                         resultado = 255
#             imagemErosao[i][j] = resultado

#     imagemAtual = imagemErosao.copy()
#     cv2.imshow("Imagem Com Erosao", imagemErosao)
#     cv2.waitKey(0)

# for n in range(NUMERO_PASSOS):
#     imagemBorda = numpy.full((imagemAtual.shape[0] + 2, imagemAtual.shape[1] + 2), 255, dtype=numpy.uint8)
#     imagemDilatacao = numpy.zeros(imagemAtual.shape, dtype=numpy.uint8)

#     for i in range(imagemAtual.shape[0]):
#         for j in range(imagemAtual.shape[1]):
#             imagemBorda[i + 1][j + 1] = imagemAtual[i][j]

#     for i in range(imagemAtual.shape[0]):
#         for j in range(imagemAtual.shape[1]):
#             resultado = 255
#             for k in range(3):
#                 for l in range(3):
#                     if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] != 255:
#                         resultado = 0
#             imagemDilatacao[i][j] = resultado

#     imagemAtual = imagemDilatacao.copy()
#     cv2.imshow("Imagem Com Dilatacao", imagemDilatacao)
#     cv2.waitKey(0)
