
import os

import cv2
import numpy

os.chdir(os.path.dirname(os.path.abspath(__file__)))



imagem = cv2.imread('montagem.jpg')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        imagemCinza[i][j] = imagem[i][j].sum() // 3

embacado = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
mascaraDetalhes = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
imagemFinal = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

for i in range(1, imagemCinza.shape[0] - 1):
    for j in range(1, imagemCinza.shape[1] - 1):
        soma = 0
        for linha in range(-1, 2):
            for coluna in range(-1, 2):
                soma += int(imagemCinza[i + linha][j + coluna])
        embacado[i][j] = soma // 9

for i in range(imagemCinza.shape[0]):
    for j in range(imagemCinza.shape[1]):
        mascaraDetalhes[i][j] = max(0, int(imagemCinza[i][j]) - int(embacado[i][j]))

for i in range(imagemCinza.shape[0]):
    for j in range(imagemCinza.shape[1]):
        imagemFinal[i][j] = min(255, int(imagemCinza[i][j]) + 2 * int(mascaraDetalhes[i][j]))

cv2.imshow("Original", imagemCinza)
cv2.imshow("Embacado", embacado)
cv2.imshow("Mascara", mascaraDetalhes)
cv2.imshow("Final Nitidez", imagemFinal)
cv2.waitKey(0)



# imagem = cv2.imread('montagem.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# horizontal = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# vertical = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# junto = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# mascaraH = [[-1, -1, -1], [0, 0, 0], [1, 1, 1]]
# mascaraV = [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]]

# for i in range(1, imagemCinza.shape[0] - 1):
#     for j in range(1, imagemCinza.shape[1] - 1):
#         somaH = 0
#         somaV = 0
#         for l in range(3):
#             for c in range(3):
#                 pixel = int(imagemCinza[i + l - 1][j + c - 1])
#                 somaH += pixel * mascaraH[l][c]
#                 somaV += pixel * mascaraV[l][c]

#         horizontal[i][j] = max(0, min(255, somaH))
#         vertical[i][j] = max(0, min(255, somaV))

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         junto[i][j] = min(255, int(horizontal[i][j]) + int(vertical[i][j]))

# cv2.imshow("Prewitt Horizontal", horizontal)
# cv2.imshow("Prewitt Vertical", vertical)
# cv2.imshow("Prewitt Junto", junto)
# cv2.waitKey(0)

# 16/06/2026 - Roberts

# imagem = cv2.imread('montagem.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# horizontal = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# vertical = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# junto = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# for i in range(imagemCinza.shape[0] - 1):
#     for j in range(imagemCinza.shape[1] - 1):
#         somaH = int(imagemCinza[i][j]) - int(imagemCinza[i + 1][j + 1])
#         somaV = int(imagemCinza[i][j + 1]) - int(imagemCinza[i + 1][j])

#         horizontal[i][j] = max(0, min(255, somaH))
#         vertical[i][j] = max(0, min(255, somaV))

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         junto[i][j] = min(255, int(horizontal[i][j]) + int(vertical[i][j]))

# cv2.imshow("Roberts Horizontal", horizontal)
# cv2.imshow("Roberts Vertical", vertical)
# cv2.imshow("Roberts Junto", junto)
# cv2.waitKey(0)

# 16/06/2026 - Sobel

# imagem = cv2.imread('montagem.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# horizontal = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# vertical = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# junto = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# mascaraH = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]
# mascaraV = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]

# for i in range(1, imagemCinza.shape[0] - 1):
#     for j in range(1, imagemCinza.shape[1] - 1):
#         somaH = 0
#         somaV = 0
#         for l in range(3):
#             for c in range(3):
#                 pixel = int(imagemCinza[i + l - 1][j + c - 1])
#                 somaH += pixel * mascaraH[l][c]
#                 somaV += pixel * mascaraV[l][c]

#         horizontal[i][j] = max(0, min(255, somaH))
#         vertical[i][j] = max(0, min(255, somaV))

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         junto[i][j] = min(255, int(horizontal[i][j]) + int(vertical[i][j]))

# cv2.imshow("Sobel Horizontal", horizontal)
# cv2.imshow("Sobel Vertical", vertical)
# cv2.imshow("Sobel Junto", junto)
# cv2.waitKey(0)

# 16/06/2026 - Laplaciano

# imagem = cv2.imread('montagem.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# lap1 = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# lap2 = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# lap3 = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
# lapFinal = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# m1 = [[0, -1, 0], [-1, 4, -1], [0, -1, 0]]
# m2 = [[-1, -1, -1], [-1, 8, -1], [-1, -1, -1]]
# m3 = [[1, -2, 1], [-2, 4, -2], [1, -2, 1]]

# for i in range(1, imagemCinza.shape[0] - 1):
#     for j in range(1, imagemCinza.shape[1] - 1):
#         s1 = 0
#         s2 = 0
#         s3 = 0
#         for l in range(3):
#             for c in range(3):
#                 pixel = int(imagemCinza[i + l - 1][j + c - 1])
#                 s1 += pixel * m1[l][c]
#                 s2 += pixel * m2[l][c]
#                 s3 += pixel * m3[l][c]

#         lap1[i][j] = max(0, min(255, s1))
#         lap2[i][j] = max(0, min(255, s2))
#         lap3[i][j] = max(0, min(255, s3))

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         lapFinal[i][j] = min(255, int(lap1[i][j]) + int(lap2[i][j]) + int(lap3[i][j]))

# cv2.imshow("Laplaciano 1", lap1)
# cv2.imshow("Laplaciano 2", lap2)
# cv2.imshow("Laplaciano 3", lap3)
# cv2.imshow("Laplaciano Junto", lapFinal)
# cv2.waitKey(0)
