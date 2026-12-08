
import os

import cv2
import numpy
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))

imagem = cv2.imread('paisagem.jpg')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
histograma = 256*[0]
pixel = list(range(256))

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        corPixel = imagem[i][j].sum() // 3
        imagemCinza[i][j] = corPixel
        histograma[corPixel] += 1

cv2.imshow("Imagem Original", imagem)
cv2.waitKey(0)

plt.xlabel('Pixel')
plt.ylabel('Quantidade')
plt.title('Histograma da Imagem')
plt.bar(pixel, histograma, color='blue')
plt.show()

cv2.imshow("Imagem Tons de Cinza", imagemCinza)
cv2.waitKey(0)

# 03/03/2026 - Histograma de cada canal e do cinza

# imagem = cv2.imread('paisagem.jpg')
# pixel = list(range(256))

# canalBlue = numpy.zeros(imagem.shape, dtype=numpy.uint8)
# canalGreen = numpy.zeros(imagem.shape, dtype=numpy.uint8)
# canalRed = numpy.zeros(imagem.shape, dtype=numpy.uint8)
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# canalBlue[:, :, 0] = imagem[:, :, 0]
# canalGreen[:, :, 1] = imagem[:, :, 1]
# canalRed[:, :, 2] = imagem[:, :, 2]

# histogramaCinza = 256*[0]

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         corPixel = imagem[i][j].sum() // 3
#         imagemCinza[i][j] = corPixel
#         histogramaCinza[corPixel] += 1

# for canal in range(3):
#     histograma = 256*[0]
#     for i in range(imagem.shape[0]):
#         for j in range(imagem.shape[1]):
#             histograma[imagem[i][j][canal]] += 1
#     plt.xlabel('Pixel')
#     plt.ylabel('Quantidade')
#     plt.title('Histograma do Canal ' + str(canal) + '')
#     plt.bar(pixel, histograma, color='blue')
#     plt.show()

# plt.xlabel('Pixel')
# plt.ylabel('Quantidade')
# plt.title('Histograma de Tons de Cinza')
# plt.bar(pixel, histogramaCinza, color='gray')
# plt.show()

# cv2.imshow("Canal Azul", canalBlue)
# cv2.waitKey(0)
# cv2.imshow("Canal Verde", canalGreen)
# cv2.waitKey(0)
# cv2.imshow("Canal Vermelho", canalRed)
# cv2.waitKey(0)
# cv2.imshow("Tons de Cinza", imagemCinza)
# cv2.waitKey(0)

# 03/03/2026 - Limiarização

# imagem = cv2.imread('arrozFeijao2.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
# histograma = 256*[0]
# pixel = list(range(256))

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         corPixel = imagem[i][j].sum() // 3
#         imagemCinza[i][j] = corPixel
#         histograma[corPixel] += 1

# imagemFeijao = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
# imagemArroz = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         corPixel = imagemCinza[i][j]
#         if corPixel >= 116:
#             imagemFeijao[i][j] = 255
#             imagemArroz[i][j] = corPixel
#         else:
#             imagemFeijao[i][j] = corPixel
#             imagemArroz[i][j] = 255

# plt.xlabel('Pixel')
# plt.ylabel('Quantidade')
# plt.title('Histograma')
# plt.bar(pixel, histograma, color='blue')
# plt.show()

# cv2.imshow("Original", imagem)
# cv2.imshow("Tons de Cinza", imagemCinza)
# cv2.imshow("Sem arroz", imagemFeijao)
# cv2.imshow("Sem feijao", imagemArroz)
# cv2.waitKey(0)

# 03/03/2026 - Isolar preto, cinza e branco

# imagem = cv2.imread('neblina.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
# histograma = 256*[0]
# pixel = list(range(256))

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         corPixel = imagem[i][j].sum() // 3
#         imagemCinza[i][j] = corPixel
#         histograma[corPixel] += 1

# preto = numpy.ones((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8) * 255
# cinza = numpy.ones((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8) * 255
# branco = numpy.ones((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8) * 255

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         corPixel = imagemCinza[i][j]
#         if 25 < corPixel < 95:
#             preto[i][j] = corPixel
#         elif 130 <= corPixel < 210:
#             cinza[i][j] = corPixel
#         elif corPixel > 230:
#             branco[i][j] = corPixel

# plt.bar(pixel, histograma, color='blue')
# plt.show()

# cv2.imshow("Preto Isolado", preto)
# cv2.imshow("Cinza Isolado", cinza)
# cv2.imshow("Branco Isolado", branco)
# cv2.waitKey(0)
