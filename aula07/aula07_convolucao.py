

import os

import cv2
import numpy

os.chdir(os.path.dirname(os.path.abspath(__file__)))



imagem = cv2.imread('taj-mahal.jpg')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        imagemCinza[i][j] = imagem[i][j].sum() // 3

cv2.imshow("Imagem Original", imagem)
cv2.imshow("Imagem Tons De Cinza", imagemCinza)
cv2.waitKey(0)

NUMERO_CONVOLUCOES = 1

mascara = [[0, 1, 0],
           [1, -4, 1],
           [0, 1, 0]]

imagemAtual = imagemCinza.copy()

for n in range(NUMERO_CONVOLUCOES):
    imagemBorda = numpy.zeros((imagemAtual.shape[0] + 2, imagemAtual.shape[1] + 2), dtype=numpy.uint8)
    imagemConvolucao = numpy.zeros(imagemAtual.shape, dtype=numpy.uint8)

    for i in range(imagemAtual.shape[0]):
        for j in range(imagemAtual.shape[1]):
            imagemBorda[i + 1][j + 1] = imagemAtual[i][j]

    for i in range(imagemAtual.shape[0]):
        for j in range(imagemAtual.shape[1]):
            resultado = 0
            for k in range(3):
                for l in range(3):
                    resultado += int(imagemBorda[i + k][j + l]) * mascara[k][l]
            resultado = abs(resultado)
            imagemConvolucao[i][j] = max(0, min(255, resultado))

    imagemAtual = imagemConvolucao.copy()

cv2.imshow("Imagem Convolucao", imagemConvolucao)
cv2.waitKey(0)
