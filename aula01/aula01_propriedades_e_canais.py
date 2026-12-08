import os

import cv2
import numpy

os.chdir(os.path.dirname(os.path.abspath(__file__)))




imagem = cv2.imread('paisagem.jpg')

print('Largura em pixels: ', end='')
print(imagem.shape[1])
print('Altura em pixels: ', end='')
print(imagem.shape[0])
print('Quantidade de canais: ', end='')
print(imagem.shape[2])

(b, g, r) = imagem[0, 0]
print('Valores do pixel [0,0] (B, G, R):', b, g, r)

cv2.imshow("Imagem Original", imagem)
cv2.waitKey(0)
cv2.imwrite('saida.jpg', imagem)

# 24/02/2026 - Conversão para tons de cinza

# imagem = cv2.imread('paisagem.jpg')

# print('Largura em pixels: ', end='')
# print(imagem.shape[1])
# print('Altura em pixels: ', end='')
# print(imagem.shape[0])
# print('Quantidade de canais: ', end='')
# print(imagem.shape[2])

# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# cv2.imshow("Imagem Original", imagem)
# cv2.waitKey(0)
# cv2.imshow("Imagem Tons De Cinza", imagemCinza)
# cv2.waitKey(0)

# 24/02/2026 - Canais B, G e R

# imagem = cv2.imread('paisagem.jpg')

# print('Largura em pixels: ', end='')
# print(imagem.shape[1])
# print('Altura em pixels: ', end='')
# print(imagem.shape[0])
# print('Quantidade de canais: ', end='')
# print(imagem.shape[2])

# canalBlue = numpy.zeros(imagem.shape, dtype=numpy.uint8)
# canalGreen = numpy.zeros(imagem.shape, dtype=numpy.uint8)
# canalRed = numpy.zeros(imagem.shape, dtype=numpy.uint8)

# canalBlue[:, :, 0] = imagem[:, :, 0]
# canalGreen[:, :, 1] = imagem[:, :, 1]
# canalRed[:, :, 2] = imagem[:, :, 2]

# cv2.imshow("Imagem Original", imagem)
# cv2.waitKey(0)
# cv2.imshow("Canal Azul", canalBlue)
# cv2.waitKey(0)
# cv2.imshow("Canal Verde", canalGreen)
# cv2.waitKey(0)
# cv2.imshow("Canal Vermelho", canalRed)
# cv2.waitKey(0)
