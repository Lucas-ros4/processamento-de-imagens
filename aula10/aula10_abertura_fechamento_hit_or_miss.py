
import os

import cv2
import numpy

os.chdir(os.path.dirname(os.path.abspath(__file__)))


imagem = cv2.imread('imagem.png')
imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

for i in range(imagem.shape[0]):
    for j in range(imagem.shape[1]):
        imagemCinza[i][j] = imagem[i][j].sum() // 3

imagemPretaBranca = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

for i in range(imagemCinza.shape[0]):
    for j in range(imagemCinza.shape[1]):
        if imagemCinza[i][j] >= 244:
            imagemPretaBranca[i][j] = 255

cv2.imshow("Imagem Original", imagem)

elementoEstruturante = [[255, 255, 255], [255, 255, 255], [255, 255, 255]]

imagemBorda = numpy.full((imagemPretaBranca.shape[0] + 2, imagemPretaBranca.shape[1] + 2), 0, dtype=numpy.uint8)
imagemErosao = numpy.zeros(imagemPretaBranca.shape, dtype=numpy.uint8)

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
        imagemErosao[i][j] = resultado

cv2.imshow("Imagem Com Erosao", imagemErosao)

imagemBorda = numpy.full((imagemErosao.shape[0] + 2, imagemErosao.shape[1] + 2), 0, dtype=numpy.uint8)
imagemAbertura = numpy.zeros(imagemErosao.shape, dtype=numpy.uint8)

for i in range(imagemErosao.shape[0]):
    for j in range(imagemErosao.shape[1]):
        imagemBorda[i + 1][j + 1] = imagemErosao[i][j]

for i in range(imagemErosao.shape[0]):
    for j in range(imagemErosao.shape[1]):
        resultado = 0
        for k in range(3):
            for l in range(3):
                if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] == 255:
                    resultado = 255
        imagemAbertura[i][j] = resultado

cv2.imshow("Imagem Abertura", imagemAbertura)
cv2.waitKey(0)


# imagem = cv2.imread('imagemJ.png')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# imagemPretaBranca = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         if imagemCinza[i][j] >= 244:
#             imagemPretaBranca[i][j] = 255

# cv2.imshow("Imagem Original", imagem)

# elementoEstruturante = [[255, 255, 255], [255, 255, 255], [255, 255, 255]]

# imagemBorda = numpy.full((imagemPretaBranca.shape[0] + 2, imagemPretaBranca.shape[1] + 2), 0, dtype=numpy.uint8)
# imagemDilatacao = numpy.zeros(imagemPretaBranca.shape, dtype=numpy.uint8)

# for i in range(imagemPretaBranca.shape[0]):
#     for j in range(imagemPretaBranca.shape[1]):
#         imagemBorda[i + 1][j + 1] = imagemPretaBranca[i][j]

# for i in range(imagemPretaBranca.shape[0]):
#     for j in range(imagemPretaBranca.shape[1]):
#         resultado = 0
#         for k in range(3):
#             for l in range(3):
#                 if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] == 255:
#                     resultado = 255
#         imagemDilatacao[i][j] = resultado

# cv2.imshow("Dilatacao", imagemDilatacao)

# imagemBorda = numpy.full((imagemDilatacao.shape[0] + 2, imagemDilatacao.shape[1] + 2), 0, dtype=numpy.uint8)
# imagemFechamento = numpy.zeros(imagemDilatacao.shape, dtype=numpy.uint8)

# for i in range(imagemDilatacao.shape[0]):
#     for j in range(imagemDilatacao.shape[1]):
#         imagemBorda[i + 1][j + 1] = imagemDilatacao[i][j]

# for i in range(imagemDilatacao.shape[0]):
#     for j in range(imagemDilatacao.shape[1]):
#         resultado = 255
#         for k in range(3):
#             for l in range(3):
#                 if elementoEstruturante[k][l] == 255 and imagemBorda[i + k][j + l] != 255:
#                     resultado = 0
#         imagemFechamento[i][j] = resultado

# cv2.imshow("Imagem Fechamento", imagemFechamento)
# cv2.waitKey(0)

# Hit-or-Miss

# imagem = cv2.imread('formas.jpg')
# imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

# for i in range(imagem.shape[0]):
#     for j in range(imagem.shape[1]):
#         imagemCinza[i][j] = imagem[i][j].sum() // 3

# pretoBranco = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

# for i in range(imagemCinza.shape[0]):
#     for j in range(imagemCinza.shape[1]):
#         if imagemCinza[i][j] < 235:
#             pretoBranco[i][j] = 255

# mascaraObjeto = numpy.array([[1, 1, 0],
#                              [1, 1, 0],
#                              [0, 0, 0]], dtype=int)

# mascaraFundo = numpy.array([[0, 0, 1],
#                             [0, 0, 1],
#                             [1, 1, 1]], dtype=int)

# cv2.imshow("Tons de Cinza", cv2.resize(imagemCinza, (284, 253), interpolation=cv2.INTER_AREA))
# cv2.imshow("Preto e Branco", cv2.resize(pretoBranco, (284, 253), interpolation=cv2.INTER_AREA))

# objetoErodido = numpy.zeros(pretoBranco.shape, dtype=numpy.uint8)
# qtdObjeto = numpy.count_nonzero(mascaraObjeto == 1)

# for i in range(1, pretoBranco.shape[0] - 1):
#     for j in range(1, pretoBranco.shape[1] - 1):
#         qtdEncontrada = 0
#         for a in range(3):
#             for b in range(3):
#                 if pretoBranco[i + a - 1][j + b - 1] == 255 and mascaraObjeto[a][b] == 1:
#                     qtdEncontrada += 1
#         if qtdEncontrada == qtdObjeto:
#             objetoErodido[i][j] = 255

# cv2.imshow("Erodida", cv2.resize(objetoErodido, (284, 253), interpolation=cv2.INTER_AREA))

# fundo = numpy.zeros(pretoBranco.shape, dtype=numpy.uint8)

# for i in range(pretoBranco.shape[0]):
#     for j in range(pretoBranco.shape[1]):
#         if pretoBranco[i][j] != 255:
#             fundo[i][j] = 255

# cv2.imshow("Complemento", cv2.resize(fundo, (284, 253), interpolation=cv2.INTER_AREA))

# fundoErodido = numpy.zeros(pretoBranco.shape, dtype=numpy.uint8)
# qtdFundo = numpy.count_nonzero(mascaraFundo == 1)

# for i in range(1, fundo.shape[0] - 1):
#     for j in range(1, fundo.shape[1] - 1):
#         qtdEncontrada = 0
#         for a in range(3):
#             for b in range(3):
#                 if fundo[i + a - 1][j + b - 1] == 255 and mascaraFundo[a][b] == 1:
#                     qtdEncontrada += 1
#         if qtdEncontrada == qtdFundo:
#             fundoErodido[i][j] = 255

# cv2.imshow("Complemento Erodida", cv2.resize(fundoErodido, (284, 253), interpolation=cv2.INTER_AREA))

# cantos = numpy.zeros(pretoBranco.shape, dtype=numpy.uint8)

# for i in range(pretoBranco.shape[0]):
#     for j in range(pretoBranco.shape[1]):
#         if objetoErodido[i][j] == 255 and fundoErodido[i][j] == 255:
#             cantos[i][j] = 255

# cv2.imshow("Intersecao", cv2.resize(cantos, (284, 253), interpolation=cv2.INTER_AREA))

# cantosDilatados = numpy.zeros(pretoBranco.shape, dtype=numpy.uint8)

# for i in range(1, cantos.shape[0] - 1):
#     for j in range(1, cantos.shape[1] - 1):
#         for a in range(3):
#             for b in range(3):
#                 if cantos[i + a - 1][j + b - 1] == 255:
#                     cantosDilatados[i][j] = 255

# cv2.imshow("Resultado Hit-or-Miss", cv2.resize(cantosDilatados, (284, 253), interpolation=cv2.INTER_AREA))
# cv2.waitKey(0)
