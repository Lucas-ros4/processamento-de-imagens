

import os

import cv2
import numpy
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))



imagem = cv2.imread('letra.png')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
histograma = 256*[0]
pixel = list(range(256))

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        corPixel = imagem[i][j].sum() // 3
        imagemCinza[i][j] = corPixel
        histograma[corPixel] += 1

imagemPretaBranca = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

for i in range(imagemCinza.shape[0]):
    for j in range(imagemCinza.shape[1]):
        if imagemCinza[i][j] < 215:
            imagemPretaBranca[i][j] = 255

plt.xlabel('Pixel')
plt.ylabel('Quantidade')
plt.title('Histograma da Imagem')
plt.bar(pixel, histograma, color='blue')
plt.show()

cv2.imshow("Imagem Tons de Cinza", imagemCinza)
cv2.imshow("Imagem Preta e Branca", imagemPretaBranca)

elementoEstruturante = [[0, 255, 0], [255, 255, 255], [0, 255, 0]]

imagemErodida = imagemPretaBranca.copy()
imagemEsqueleto = numpy.zeros(imagemPretaBranca.shape, dtype=numpy.uint8)

while numpy.sum(imagemErodida) > 0:

    imagemBorda = numpy.full((imagemErodida.shape[0] + 2, imagemErodida.shape[1] + 2), 255, dtype=numpy.uint8)
    proximaErosao = numpy.zeros(imagemErodida.shape, dtype=numpy.uint8)

    for i in range(imagemErodida.shape[0]):
        for j in range(imagemErodida.shape[1]):
            imagemBorda[i + 1][j + 1] = imagemErodida[i][j]

    for i in range(imagemErodida.shape[0]):
        for j in range(imagemErodida.shape[1]):
            resultado = 255
            for k in range(3):
                for l in range(3):
                    if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] != 255:
                        resultado = 0
            proximaErosao[i][j] = resultado

    imagemBorda = numpy.full((proximaErosao.shape[0] + 2, proximaErosao.shape[1] + 2), 0, dtype=numpy.uint8)
    imagemAberta = numpy.zeros(proximaErosao.shape, dtype=numpy.uint8)

    for i in range(proximaErosao.shape[0]):
        for j in range(proximaErosao.shape[1]):
            imagemBorda[i + 1][j + 1] = proximaErosao[i][j]

    for i in range(proximaErosao.shape[0]):
        for j in range(proximaErosao.shape[1]):
            resultado = 0
            for k in range(3):
                for l in range(3):
                    if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] == 255:
                        resultado = 255
            imagemAberta[i][j] = resultado

    for i in range(imagemErodida.shape[0]):
        for j in range(imagemErodida.shape[1]):
            if imagemErodida[i][j] == 255 and imagemAberta[i][j] == 0:
                imagemEsqueleto[i][j] = 255

    imagemErodida = proximaErosao.copy()

esqueletoNaOriginal = numpy.zeros(imagemPretaBranca.shape, dtype=numpy.uint8)

for i in range(imagemPretaBranca.shape[0]):
    for j in range(imagemPretaBranca.shape[1]):
        if imagemPretaBranca[i][j] == 255 and imagemEsqueleto[i][j] == 0:
            esqueletoNaOriginal[i][j] = 255

cv2.imshow("Esqueleto Isolado", imagemEsqueleto)
cv2.imshow("Esqueleto dentro da Imagem", esqueletoNaOriginal)
cv2.waitKey(0)
