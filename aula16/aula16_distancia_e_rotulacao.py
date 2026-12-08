

import os

import cv2
import numpy

os.chdir(os.path.dirname(os.path.abspath(__file__)))


imagem = cv2.imread('retangulo.jpg')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        imagemCinza[i][j] = imagem[i][j].sum() // 3

pretoBranco = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

for i in range(imagemCinza.shape[0]):
    for j in range(imagemCinza.shape[1]):
        if imagemCinza[i][j] > 80:
            pretoBranco[i][j] = 255

mapaDistancia = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
linhaEsqueleto = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
distanciaMaxima = 0

for i in range(pretoBranco.shape[0]):
    for j in range(pretoBranco.shape[1]):
        if pretoBranco[i][j] != 255:

            cima = 0
            while i - cima >= 0 and pretoBranco[i - cima][j] != 255:
                cima += 1

            baixo = 0
            while i + baixo < pretoBranco.shape[0] and pretoBranco[i + baixo][j] != 255:
                baixo += 1

            esquerda = 0
            while j - esquerda >= 0 and pretoBranco[i][j - esquerda] != 255:
                esquerda += 1

            direita = 0
            while j + direita < pretoBranco.shape[1] and pretoBranco[i][j + direita] != 255:
                direita += 1

            menor = min(cima, baixo, esquerda, direita)

            mapaDistancia[i][j] = menor
            if menor > distanciaMaxima:
                distanciaMaxima = menor

for i in range(mapaDistancia.shape[0]):
    for j in range(mapaDistancia.shape[1]):
        if mapaDistancia[i][j] == distanciaMaxima and distanciaMaxima > 0:
            linhaEsqueleto[i][j] = 255

cv2.imshow("Preto e Branco", pretoBranco)
cv2.imshow("Esqueleto", mapaDistancia * 5)
cv2.imshow("Linha Esqueleto", linhaEsqueleto)
cv2.waitKey(0)


# imagem = cv2.imread('imagem.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# pretoBranco = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         if imagemCinza[i][j] > 80:
#             pretoBranco[i][j] = 255

# rotulos = numpy.zeros(imagemCinza.shape, dtype=int)
# rotuloAtual = 1

# for i in range(1, pretoBranco.shape[0]):
#     for j in range(1, pretoBranco.shape[1]):
#         if pretoBranco[i][j] != 255:

#             esquerda = rotulos[i][j - 1]
#             cima = rotulos[i - 1][j]

#             if esquerda != 0:
#                 rotulos[i][j] = esquerda
#                 if cima != 0 and cima != esquerda:
#                     for x in range(pretoBranco.shape[0]):
#                         for y in range(pretoBranco.shape[1]):
#                             if rotulos[x][y] == cima:
#                                 rotulos[x][y] = esquerda
#             elif cima != 0:
#                 rotulos[i][j] = cima
#             else:
#                 rotulos[i][j] = rotuloAtual
#                 rotuloAtual += 1

# encontrados = []
# imagemRotulada = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# for i in range(rotulos.shape[0]):
#     for j in range(rotulos.shape[1]):
#         valor = rotulos[i][j]
#         if valor != 0:
#             if valor not in encontrados:
#                 encontrados.append(valor)
#             imagemRotulada[i][j] = (valor * 35) % 255
#         else:
#             imagemRotulada[i][j] = 255

# print("Componentes: " + str(len(encontrados)))

# cv2.imshow("Preto e Branco", pretoBranco)
# cv2.imshow("Componentes Rotulados", imagemRotulada)
# cv2.waitKey(0)

# 23/06/2026 - Rotulação (8 vizinhos)

# imagem = cv2.imread('imagem.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# pretoBranco = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         if imagemCinza[i][j] > 80:
#             pretoBranco[i][j] = 255

# rotulos = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# rotuloAtual = 1

# for i in range(1, pretoBranco.shape[0] - 1):
#     for j in range(1, pretoBranco.shape[1] - 1):
#         if pretoBranco[i][j] != 255:

#             vizinhos = [rotulos[i - 1][j - 1],
#                         rotulos[i - 1][j],
#                         rotulos[i - 1][j + 1],
#                         rotulos[i][j - 1]]

#             vizinhosRotulados = []
#             for v in vizinhos:
#                 if v != 0:
#                     vizinhosRotulados.append(v)

#             if len(vizinhosRotulados) > 0:
#                 menorRotulo = min(vizinhosRotulados)
#                 rotulos[i][j] = menorRotulo

#                 for v in vizinhosRotulados:
#                     if v != menorRotulo:
#                         for x in range(pretoBranco.shape[0]):
#                             for y in range(pretoBranco.shape[1]):
#                                 if rotulos[x][y] == v:
#                                     rotulos[x][y] = menorRotulo
#             else:
#                 rotulos[i][j] = rotuloAtual
#                 rotuloAtual += 1

# encontrados = []

# for i in range(rotulos.shape[0]):
#     for j in range(rotulos.shape[1]):
#         valor = rotulos[i][j]
#         if valor != 0:
#             if valor not in encontrados:
#                 encontrados.append(valor)
#             rotulos[i][j] = valor * 35
#         else:
#             rotulos[i][j] = 255

# print("Componentes: " + str(len(encontrados)))

# cv2.imshow("Preto e Branco", pretoBranco)
# cv2.imshow("Componentes Rotulados", rotulos)
# cv2.waitKey(0)
