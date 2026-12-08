
import os

import cv2
import numpy

os.chdir(os.path.dirname(os.path.abspath(__file__)))



imagem = cv2.imread('rosto.png')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        imagemCinza[i][j] = imagem[i][j].sum() // 3

imagemPretaBranca = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

for i in range(imagemCinza.shape[0]):
    for j in range(imagemCinza.shape[1]):
        if imagemCinza[i][j] >= 200:
            imagemPretaBranca[i][j] = 255

cv2.imshow("Imagem Preta e Branca", imagemPretaBranca)

elementoQuadrado = [[255, 255, 255], [255, 255, 255], [255, 255, 255]]
elementoCruz = [[0, 255, 0], [255, 255, 255], [0, 255, 0]]

elementoEstruturante = elementoQuadrado
imagemBorda = numpy.full((imagemPretaBranca.shape[0] + 2, imagemPretaBranca.shape[1] + 2), 255, dtype=numpy.uint8)
erosaoQuadrado = numpy.zeros(imagemPretaBranca.shape, dtype=numpy.uint8)

for i in range(imagemPretaBranca.shape[0]):
    for j in range(imagemPretaBranca.shape[1]):
        imagemBorda[i + 1][j + 1] = imagemPretaBranca[i][j]

for i in range(imagemPretaBranca.shape[0]):
    for j in range(imagemPretaBranca.shape[1]):
        resultado = 255
        for k in range(3):
            for l in range(3):
                if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] != 255:
                    resultado = 0
        erosaoQuadrado[i][j] = resultado

fronteiraQuadrado = numpy.zeros(imagemPretaBranca.shape, dtype=numpy.uint8)
for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        fronteiraQuadrado[i][j] = max(0, int(imagemPretaBranca[i][j]) - int(erosaoQuadrado[i][j]))

cv2.imshow("Extracao Quadrado", fronteiraQuadrado)

elementoEstruturante = elementoCruz
imagemBorda = numpy.full((imagemPretaBranca.shape[0] + 2, imagemPretaBranca.shape[1] + 2), 255, dtype=numpy.uint8)
erosaoCruz = numpy.zeros(imagemPretaBranca.shape, dtype=numpy.uint8)

for i in range(imagemPretaBranca.shape[0]):
    for j in range(imagemPretaBranca.shape[1]):
        imagemBorda[i + 1][j + 1] = imagemPretaBranca[i][j]

for i in range(imagemPretaBranca.shape[0]):
    for j in range(imagemPretaBranca.shape[1]):
        resultado = 255
        for k in range(3):
            for l in range(3):
                if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] != 255:
                    resultado = 0
        erosaoCruz[i][j] = resultado

fronteiraCruz = numpy.zeros(imagemPretaBranca.shape, dtype=numpy.uint8)
for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        fronteiraCruz[i][j] = max(0, int(imagemPretaBranca[i][j]) - int(erosaoCruz[i][j]))

cv2.imshow("Extracao Cruz", fronteiraCruz)
cv2.waitKey(0)


# imagem = cv2.imread('buracos.png')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# objeto = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# complemento = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         if imagemCinza[i][j] < 128:
#             complemento[i][j] = 255
#         else:
#             objeto[i][j] = 255

# cv2.imshow("Imagem Original", objeto)
# cv2.imshow("Complemento", complemento)

# pixelsSemente = [[33, 33], [103, 27], [200, 25]]

# elementoEstruturante = [[0, 255, 0], [255, 255, 255], [0, 255, 0]]

# buracos = numpy.zeros(objeto.shape, dtype=numpy.uint8)
# for p in pixelsSemente:
#     buracos[p[1], p[0]] = 255

# anterior = numpy.zeros(objeto.shape, dtype=numpy.uint8)

# while not numpy.array_equal(anterior, buracos):
#     anterior = buracos.copy()

#     imagemBorda = numpy.full((buracos.shape[0] + 2, buracos.shape[1] + 2), 0, dtype=numpy.uint8)
#     dilatada = numpy.zeros(buracos.shape, dtype=numpy.uint8)

#     for i in range(buracos.shape[0]):
#         for j in range(buracos.shape[1]):
#             imagemBorda[i + 1][j + 1] = buracos[i][j]

#     for i in range(buracos.shape[0]):
#         for j in range(buracos.shape[1]):
#             resultado = 0
#             for k in range(3):
#                 for l in range(3):
#                     if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] == 255:
#                         resultado = 255
#             dilatada[i][j] = resultado

#     for i in range(buracos.shape[0]):
#         for j in range(buracos.shape[1]):
#             if dilatada[i][j] == 255 and complemento[i][j] == 255:
#                 buracos[i][j] = 255
#             else:
#                 buracos[i][j] = 0

# imagemPreenchida = numpy.zeros(objeto.shape, dtype=numpy.uint8)

# for i in range(objeto.shape[0]):
#     for j in range(objeto.shape[1]):
#         if objeto[i][j] == 255 or buracos[i][j] == 255:
#             imagemPreenchida[i][j] = 255

# cv2.imshow("Resultado do Preenchimento", imagemPreenchida)
# cv2.waitKey(0)
