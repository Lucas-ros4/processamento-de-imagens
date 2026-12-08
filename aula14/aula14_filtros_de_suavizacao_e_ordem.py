
import os

import cv2
import numpy

os.chdir(os.path.dirname(os.path.abspath(__file__)))


imagem = cv2.imread('cristo.webp')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        imagemCinza[i][j] = imagem[i][j].sum() // 3

cv2.imshow("Tom de Cinza", imagemCinza)
cv2.waitKey(0)

comBorda = numpy.zeros((imagem.shape[0] + 2, imagem.shape[1] + 2), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        comBorda[i + 1][j + 1] = imagemCinza[i][j]

cv2.imshow("Imagem com Borda", comBorda)
cv2.waitKey(0)

mascara = [[1, 1, 1],
           [1, 1, 1],
           [1, 1, 1]]

auxiliar = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for repeticao in range(3):
    for i in range(imagem.shape[0]):
        for j in range(imagem.shape[1]):
            soma = 0
            for linha in range(3):
                for coluna in range(3):
                    soma += int(comBorda[i + linha][j + coluna]) * mascara[linha][coluna]

            auxiliar[i][j] = max(0, min(255, int(soma / 9)))

    comBorda[1:-1, 1:-1] = auxiliar

cv2.imshow("Filtro Passa-Baixa", auxiliar)
cv2.waitKey(0)


# imagem = cv2.imread('cristo.webp')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# cv2.imshow("Tom de Cinza", imagemCinza)
# cv2.waitKey(0)

# comBorda = numpy.zeros((imagem.shape[0] + 2, imagem.shape[1] + 2), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         comBorda[i + 1][j + 1] = imagemCinza[i][j]

# cv2.imshow("Imagem com Borda", comBorda)
# cv2.waitKey(0)

# mascara = [[1, 2, 1],
#            [2, 4, 2],
#            [1, 2, 1]]

# auxiliar = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for repeticao in range(3):
#     for i in range(imagem.shape[0]):
#         for j in range(imagem.shape[1]):
#             soma = 0
#             for linha in range(3):
#                 for coluna in range(3):
#                     soma += int(comBorda[i + linha][j + coluna]) * mascara[linha][coluna]

#             auxiliar[i][j] = max(0, min(255, int(soma / 16)))

#     comBorda[1:-1, 1:-1] = auxiliar

# cv2.imshow("Filtro Gaussiano", auxiliar)
# cv2.waitKey(0)

# 09/06/2026 - Filtro de mediana

# imagem = cv2.imread('perry.png')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# cv2.imshow("Tom de Cinza", imagemCinza)
# cv2.waitKey(0)

# comBorda = numpy.zeros((imagem.shape[0] + 2, imagem.shape[1] + 2), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         comBorda[i + 1][j + 1] = imagemCinza[i][j]

# cv2.imshow("Imagem com Borda", comBorda)
# cv2.waitKey(0)

# auxiliar = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for repeticao in range(3):
#     for i in range(imagem.shape[0]):
#         for j in range(imagem.shape[1]):
#             vizinhos = []
#             for linha in range(3):
#                 for coluna in range(3):
#                     vizinhos.append(comBorda[i + linha][j + coluna])

#             vizinhos.sort()
#             auxiliar[i][j] = vizinhos[4]

#     comBorda[1:-1, 1:-1] = auxiliar

# cv2.imshow("Filtro de Mediana", auxiliar)
# cv2.waitKey(0)

# 09/06/2026 - Filtro de moda

# imagem = cv2.imread('perry.png')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# cv2.imshow("Tom de Cinza", imagemCinza)
# cv2.waitKey(0)

# comBorda = numpy.zeros((imagem.shape[0] + 2, imagem.shape[1] + 2), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         comBorda[i + 1][j + 1] = imagemCinza[i][j]

# cv2.imshow("Imagem com Borda", comBorda)
# cv2.waitKey(0)

# auxiliar = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for repeticao in range(3):
#     for i in range(imagem.shape[0]):
#         for j in range(imagem.shape[1]):
#             vizinhos = []
#             for linha in range(3):
#                 for coluna in range(3):
#                     vizinhos.append(comBorda[i + linha][j + coluna])

#             moda = vizinhos[0]
#             maiorContagem = 0

#             for valor in vizinhos:
#                 contagem = vizinhos.count(valor)
#                 if contagem > maiorContagem:
#                     maiorContagem = contagem
#                     moda = valor

#             auxiliar[i][j] = moda

#     comBorda[1:-1, 1:-1] = auxiliar

# cv2.imshow("Filtro de Moda", auxiliar)
# cv2.waitKey(0)

# 09/06/2026 - Filtro de ordem (máximo)

# imagem = cv2.imread('perry.png')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# cv2.imshow("Tom de Cinza", imagemCinza)
# cv2.waitKey(0)

# comBorda = numpy.zeros((imagem.shape[0] + 2, imagem.shape[1] + 2), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         comBorda[i + 1][j + 1] = imagemCinza[i][j]

# cv2.imshow("Imagem com Borda", comBorda)
# cv2.waitKey(0)

# auxiliar = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for repeticao in range(3):
#     for i in range(imagem.shape[0]):
#         for j in range(imagem.shape[1]):
#             vizinhos = []
#             for linha in range(3):
#                 for coluna in range(3):
#                     vizinhos.append(comBorda[i + linha][j + coluna])

#             vizinhos.sort()
#             auxiliar[i][j] = vizinhos[8]

#     comBorda[1:-1, 1:-1] = auxiliar

# cv2.imshow("Filtro de Ordem (Maximo)", auxiliar)
# cv2.waitKey(0)
