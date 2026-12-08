
import os

import cv2
import numpy
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))


imagem = cv2.imread('bxcontraste.png')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
histograma = 256*[0]
pixel = list(range(256))

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        corPixel = imagem[i][j].sum() // 3
        imagemCinza[i][j] = corPixel
        histograma[corPixel] += 1

imagemMelhorada = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
histogramaMelhorado = 256*[0]

r1 = 100
r2 = 155

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        corPixel = int(imagemCinza[i][j])

        if corPixel <= r1:
            valor = 0
        elif corPixel >= r2:
            valor = 255
        else:
            valor = int(255 * ((corPixel - r1) / (r2 - r1)))

        imagemMelhorada[i][j] = valor
        histogramaMelhorado[valor] += 1

cv2.imshow("Original", imagemCinza)
cv2.imshow("Expandida", imagemMelhorada)
cv2.waitKey(0)

plt.bar(pixel, histograma, color='blue')
plt.title('Histograma Original')
plt.show()

plt.bar(pixel, histogramaMelhorado, color='red')
plt.title('Histograma Expandido')
plt.show()

# imagem = cv2.imread('paisagem.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
# histograma = 256*[0]
# pixel = list(range(256))

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         corPixel = imagem[i][j].sum() // 3
#         imagemCinza[i][j] = corPixel
#         histograma[corPixel] += 1

# totalPixels = imagem.shape[0] * imagem.shape[1]

# pr = 256*[0]
# sk = 256*[0]
# for i in range(256):
#     pr[i] = histograma[i] / totalPixels
#     if i == 0:
#         sk[i] = pr[i]
#     else:
#         sk[i] = sk[i - 1] + pr[i]

# tk = 256*[0]
# for i in range(256):
#     tk[i] = int(sk[i] * 255)

# imagemEqualizada = imagemCinza.copy()
# histogramaEqualizado = 256*[0]

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         corEqualizada = tk[imagemCinza[i][j]]
#         imagemEqualizada[i][j] = corEqualizada
#         histogramaEqualizado[corEqualizada] += 1

# plt.figure()
# plt.bar(pixel, histograma, color='blue')
# plt.title('Histograma Original')
# plt.xlabel('Tom de Cinza')
# plt.ylabel('Quantidade de Pixels')
# plt.show()

# plt.figure()
# plt.bar(pixel, pr, color='orange')
# plt.title('Histograma Normalizado')
# plt.xlabel('Tom de Cinza')
# plt.ylabel('Probabilidade (pr)')
# plt.show()

# plt.figure()
# plt.bar(pixel, sk, color='green')
# plt.title('Histograma Normalizado Acumulado')
# plt.xlabel('Tom de Cinza')
# plt.ylabel('Probabilidade Acumulada (sk)')
# plt.show()

# plt.figure()
# plt.bar(pixel, histogramaEqualizado, color='red')
# plt.title('Histograma Equalizado')
# plt.xlabel('Tom de Cinza')
# plt.ylabel('Quantidade de Pixels')
# plt.show()

# cv2.imshow("Imagem Cinza", imagemCinza)
# cv2.imshow("Imagem Equalizada", imagemEqualizada)
# cv2.waitKey(0)
