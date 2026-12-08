
import os

import cv2
import numpy

os.chdir(os.path.dirname(os.path.abspath(__file__)))


imagem = cv2.imread('raiox.jpg')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        imagemCinza[i][j] = imagem[i][j].sum() // 3

imagemPretoBranco = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

for i in range(imagemCinza.shape[0]):
    for j in range(imagemCinza.shape[1]):
        if imagemCinza[i][j] > 205:
            imagemPretoBranco[i][j] = 255

cv2.imshow("Imagem Original", imagem)
cv2.imshow("Preto e Branco", imagemPretoBranco)

elementoEstruturante = [[255, 255, 255], [255, 255, 255], [255, 255, 255]]

imagemBorda = numpy.full((imagemPretoBranco.shape[0] + 2, imagemPretoBranco.shape[1] + 2), 0, dtype=numpy.uint8)
imagemErodida = numpy.zeros(imagemPretoBranco.shape, dtype=numpy.uint8)

for i in range(imagemPretoBranco.shape[0]):
    for j in range(imagemPretoBranco.shape[1]):
        imagemBorda[i + 1][j + 1] = imagemPretoBranco[i][j]

for i in range(imagemPretoBranco.shape[0]):
    for j in range(imagemPretoBranco.shape[1]):
        resultado = 255
        for k in range(3):
            for l in range(3):
                if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] != 255:
                    resultado = 0
        imagemErodida[i][j] = resultado

cv2.imshow("Erosao", imagemErodida)

elementoEstruturante = [[0, 255, 0], [255, 255, 255], [0, 255, 0]]

visitados = numpy.zeros(imagemErodida.shape, dtype=numpy.uint8)
imagemFinal = numpy.zeros(imagemErodida.shape, dtype=numpy.uint8)

for iSemente in range(imagemErodida.shape[0]):
    for jSemente in range(imagemErodida.shape[1]):

        if imagemErodida[iSemente][jSemente] == 255 and visitados[iSemente][jSemente] == 0:

            componente = numpy.zeros(imagemErodida.shape, dtype=numpy.uint8)
            componente[iSemente][jSemente] = 255
            anterior = numpy.zeros(imagemErodida.shape, dtype=numpy.uint8)

            while not numpy.array_equal(anterior, componente):
                anterior = componente.copy()

                imagemBorda = numpy.full((componente.shape[0] + 2, componente.shape[1] + 2), 0, dtype=numpy.uint8)
                dilatado = numpy.zeros(componente.shape, dtype=numpy.uint8)

                for i in range(componente.shape[0]):
                    for j in range(componente.shape[1]):
                        imagemBorda[i + 1][j + 1] = componente[i][j]

                for i in range(componente.shape[0]):
                    for j in range(componente.shape[1]):
                        resultado = 0
                        for k in range(3):
                            for l in range(3):
                                if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] == 255:
                                    resultado = 255
                        dilatado[i][j] = resultado

                for i in range(componente.shape[0]):
                    for j in range(componente.shape[1]):
                        if dilatado[i][j] == 255 and imagemPretoBranco[i][j] == 255:
                            componente[i][j] = 255
                        else:
                            componente[i][j] = 0

            for i in range(imagemErodida.shape[0]):
                for j in range(imagemErodida.shape[1]):
                    if componente[i][j] == 255:
                        imagemFinal[i][j] = 255
                        visitados[i][j] = 255

cv2.imshow("Componentes Extraidos", imagemFinal)
cv2.waitKey(0)
