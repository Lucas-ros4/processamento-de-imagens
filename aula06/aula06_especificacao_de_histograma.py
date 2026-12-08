
import os

import cv2
import numpy
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))



imagem = cv2.imread('imagem.png')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
histograma = 256*[0]
pixel = list(range(256))

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        corPixel = imagem[i][j].sum() // 3
        imagemCinza[i][j] = corPixel
        histograma[corPixel] += 1

totalPixels = imagem.shape[0] * imagem.shape[1]

pr = 256*[0]
somatorio = 256*[0]
for i in range(256):
    pr[i] = histograma[i] / totalPixels
    if i == 0:
        somatorio[i] = pr[i]
    else:
        somatorio[i] = somatorio[i - 1] + pr[i]

tk = 256*[0]
for i in range(256):
    tk[i] = int(somatorio[i] * 255)

pz = 256*[0]
for x in range(256):
    if x >= 100 and x <= 150:
        pz[x] = 100

somaPz = sum(pz)

pzNormalizado = 256*[0]
vk = 256*[0]
vk255 = 256*[0]
for i in range(256):
    pzNormalizado[i] = pz[i] / somaPz
    if i == 0:
        vk[i] = pzNormalizado[i]
    else:
        vk[i] = vk[i - 1] + pzNormalizado[i]
    vk255[i] = int(vk[i] * 255)

mapa = 256*[0]
for i in range(256):
    menorDiferenca = 999
    for j in range(256):
        diferenca = abs(somatorio[i] - vk[j])
        if diferenca < menorDiferenca:
            menorDiferenca = diferenca
            mapa[i] = j

imagemEqualizada = imagemCinza.copy()
imagemEspecificada = imagemCinza.copy()
histogramaEqualizado = 256*[0]
histogramaEspecificado = 256*[0]

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        corOriginal = imagemCinza[i, j]

        corEq = tk[corOriginal]
        imagemEqualizada[i, j] = corEq
        histogramaEqualizado[corEq] += 1

        corEsp = mapa[corOriginal]
        imagemEspecificada[i, j] = corEsp
        histogramaEspecificado[corEsp] += 1

cv2.imshow("Original", imagemCinza)
cv2.imshow("Equalizada", imagemEqualizada)
cv2.imshow("Especificada", imagemEspecificada)
cv2.waitKey(0)

graficos = [
    ("Histograma", histograma),
    ("Histograma Normalizado", pr),
    ("Histograma Normalizado Acumulado", somatorio),
    ("Histograma Equalizado", histogramaEqualizado),
    ("Histograma Especificado", pz),
    ("Histograma Especificado Normalizado", pzNormalizado),
    ("Histograma Especificado Normalizado Acumulado", vk),
    ("Histograma Especificado Acumulado (escalado até 255)", vk255),
    ("Mapeamento", mapa),
    ("Histograma Após Especificação", histogramaEspecificado),
]

for titulo, valores in graficos:
    plt.figure()
    plt.bar(pixel, valores, color='black', width=1)
    plt.title(titulo)
    plt.xlabel("Cor")
    plt.ylabel("Quantidade")
    plt.show()
