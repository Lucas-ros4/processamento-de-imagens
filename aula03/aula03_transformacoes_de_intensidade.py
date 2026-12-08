

import os

import cv2
import numpy
import matplotlib.pyplot as plt

os.chdir(os.path.dirname(os.path.abspath(__file__)))

imagem = cv2.imread('arroz-feijao.jpg')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        imagemCinza[i][j] = imagem[i][j].sum() // 3

r = list(range(256))

funcao1 = [min(255, i * 2) for i in range(256)]
funcao2 = [min(255, i + 100) for i in range(256)]
funcao3 = [255 - i for i in range(256)]
funcao4 = [int((i ** 2) / 256) for i in range(256)]

s1 = numpy.zeros_like(imagemCinza)
s2 = numpy.zeros_like(imagemCinza)
s3 = numpy.zeros_like(imagemCinza)
s4 = numpy.zeros_like(imagemCinza)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        pixel = imagemCinza[i][j]
        s1[i][j] = funcao1[pixel]
        s2[i][j] = funcao2[pixel]
        s3[i][j] = funcao3[pixel]
        s4[i][j] = funcao4[pixel]

graficos = [
    (funcao1, 's=2r', 'Transformacao s=2r', 'blue'),
    (funcao2, 's=r+100', 'Transformacao Brilho (+100)', 'orange'),
    (funcao3, 's=255-r', 'Transformacao Negativo', 'green'),
    (funcao4, 's=r²/256', 'Transformacao Parabolica', 'red'),
]

for funcao, rotulo, titulo, cor in graficos:
    plt.figure(figsize=(6, 4))
    plt.plot(r, funcao, label=rotulo, color=cor)
    plt.xlabel('Origem (r)')
    plt.ylabel('Destino (s)')
    plt.title(titulo)
    plt.legend()
    plt.show()

cv2.imshow("Original", imagem)
cv2.imshow("Cinza", imagemCinza)
cv2.imshow("2r", s1)
cv2.imshow("Brilho", s2)
cv2.imshow("Negativo", s3)
cv2.imshow("Parabolica", s4)
cv2.waitKey(0)
