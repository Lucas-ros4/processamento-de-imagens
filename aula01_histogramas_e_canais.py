"""
Aula 1 - Histogramas, Separação de Canais e Segmentação por Intensidade
Processamento de Imagens - Optativa
"""

import cv2
import numpy
import matplotlib.pyplot as plt


# ============================================================
# EXERCÍCIO 1: Separação de Canais BGR e Histogramas Individuais
# ============================================================
def exercicio1_canais_e_histograma():
    imagem = cv2.imread('canetaAzul.png')
    if imagem is None:
        print("Erro: não foi possível carregar 'canetaAzul.png'")
        return

    print(f"Largura: {imagem.shape[1]}, Altura: {imagem.shape[0]}")

    # Separação dos canais mantendo 3 dimensões para visualização colorida
    canalBlue = numpy.zeros(imagem.shape, dtype=numpy.uint8)
    canalGreen = numpy.zeros(imagem.shape, dtype=numpy.uint8)
    canalRed = numpy.zeros(imagem.shape, dtype=numpy.uint8)

    canalBlue[:, :, 0] = imagem[:, :, 0]
    canalGreen[:, :, 1] = imagem[:, :, 1]
    canalRed[:, :, 2] = imagem[:, :, 2]

    cv2.imshow("Canal Blue", canalBlue)
    cv2.imshow("Canal Green", canalGreen)
    cv2.imshow("Canal Red", canalRed)

    # Cálculo dos histogramas manualmente
    pixel = list(range(256))
    ABlue = [0] * 256
    AGreen = [0] * 256
    ARed = [0] * 256

    for i in range(imagem.shape[0]):
        for j in range(imagem.shape[1]):
            ABlue[imagem[i, j, 0]] += 1
            AGreen[imagem[i, j, 1]] += 1
            ARed[imagem[i, j, 2]] += 1

    # Plot dos histogramas
    plt.figure(figsize=(12, 8))

    plt.subplot(3, 1, 1)
    plt.bar(pixel, ABlue, color='blue')
    plt.ylabel('Quantidade')
    plt.title('Histograma - Canal Azul')

    plt.subplot(3, 1, 2)
    plt.bar(pixel, AGreen, color='green')
    plt.ylabel('Quantidade')
    plt.title('Histograma - Canal Verde')

    plt.subplot(3, 1, 3)
    plt.bar(pixel, ARed, color='red')
    plt.xlabel('Pixel')
    plt.ylabel('Quantidade')
    plt.title('Histograma - Canal Vermelho')

    plt.tight_layout()
    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ============================================================
# EXERCÍCIO 2: Conversão para Cinza, Histograma e Thresholding
# (Segmentação de arroz e feijão)
# ============================================================
def exercicio2_segmentacao_arroz_feijao():
    imagem = cv2.imread('arrozFeijao.jpg')
    if imagem is None:
        print("Erro: não foi possível carregar 'arrozFeijao.jpg'")
        return

    pixel = list(range(256))

    # Separação dos canais (visualização)
    canalBlue = numpy.zeros(imagem.shape, dtype=numpy.uint8)
    canalGreen = numpy.zeros(imagem.shape, dtype=numpy.uint8)
    canalRed = numpy.zeros(imagem.shape, dtype=numpy.uint8)
    canalBlue[:, :, 0] = imagem[:, :, 0]
    canalGreen[:, :, 1] = imagem[:, :, 1]
    canalRed[:, :, 2] = imagem[:, :, 2]

    # Conversão para cinza e histograma
    histograma = numpy.zeros(256, dtype=numpy.int64)
    imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

    for i in range(imagem.shape[0]):
        for j in range(imagem.shape[1]):
            imagemCinza[i][j] = imagem[i][j].sum() // 3
            histograma[imagemCinza[i][j]] += 1

    # Cópias para segmentação por corte (thresholding)
    imagem_copia = imagemCinza.copy()   # Destaca feijão
    imagem_copia2 = imagemCinza.copy()  # Destaca arroz

    for i in range(imagem_copia.shape[0]):
        for j in range(imagem_copia.shape[1]):
            if imagem_copia[i][j] <= 150:
                imagem_copia[i][j] = 250

    for i in range(imagem_copia2.shape[0]):
        for j in range(imagem_copia2.shape[1]):
            if imagem_copia2[i][j] >= 150:
                imagem_copia2[i][j] = 0

    cv2.imshow("Imagem Original", imagem)
    cv2.imshow("Imagem Cinza", imagemCinza)
    cv2.imshow("Feijao", imagem_copia)
    cv2.imshow("Arroz", imagem_copia2)

    plt.xlabel("Pixel")
    plt.ylabel("Quantidade")
    plt.title("Histograma da imagem em tons de Cinza")
    plt.bar(pixel, histograma, color='blue')
    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ============================================================
# EXERCÍCIO 3: Segmentação de Cores (Bolinhas)
# ============================================================
def exercicio3_segmentacao_bolinhas():
    imagem = cv2.imread('bolinhas.jpg')
    if imagem is None:
        print("Erro: não foi possível carregar 'bolinhas.jpg'")
        return

    pixel = list(range(256))

    # Separação dos canais
    canalBlue = numpy.zeros(imagem.shape, dtype=numpy.uint8)
    canalGreen = numpy.zeros(imagem.shape, dtype=numpy.uint8)
    canalRed = numpy.zeros(imagem.shape, dtype=numpy.uint8)
    canalBlue[:, :, 0] = imagem[:, :, 0]
    canalGreen[:, :, 1] = imagem[:, :, 1]
    canalRed[:, :, 2] = imagem[:, :, 2]

    # Conversão para cinza e histograma
    histograma = numpy.zeros(256, dtype=numpy.int64)
    imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

    for i in range(imagem.shape[0]):
        for j in range(imagem.shape[1]):
            imagemCinza[i][j] = imagem[i][j].sum() // 3
            histograma[imagemCinza[i][j]] += 1

    # Segmentação por faixas de intensidade
    imagem_copia = imagemCinza.copy()   # Verde
    imagem_copia2 = imagemCinza.copy()  # Vermelho
    imagem_copia3 = imagemCinza.copy()  # Amarelo
    imagem_copia4 = imagemCinza.copy()  # Azul

    for i in range(imagem_copia.shape[0]):
        for j in range(imagem_copia.shape[1]):
            v = imagem_copia[i][j]
            if v >= 150 or v <= 100:
                imagem_copia[i][j] = 250

    for i in range(imagem_copia2.shape[0]):
        for j in range(imagem_copia2.shape[1]):
            v = imagem_copia2[i][j]
            if v >= 80 or v <= 50:
                imagem_copia2[i][j] = 250

    for i in range(imagem_copia3.shape[0]):
        for j in range(imagem_copia3.shape[1]):
            v = imagem_copia3[i][j]
            if v >= 200 or v <= 150:
                imagem_copia3[i][j] = 250

    for i in range(imagem_copia4.shape[0]):
        for j in range(imagem_copia4.shape[1]):
            v = imagem_copia4[i][j]
            if v >= 100 or v <= 80:
                imagem_copia4[i][j] = 250

    cv2.imshow("Imagem Original", imagem)
    cv2.imshow("Verde", imagem_copia)
    cv2.imshow("Vermelho", imagem_copia2)
    cv2.imshow("Amarelo", imagem_copia3)
    cv2.imshow("Azul", imagem_copia4)

    plt.title("Histograma da imagem em tons de cinza")
    plt.bar(pixel, histograma, color="blue")
    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ============================================================
# EXECUÇÃO
# Descomente o exercício que deseja executar:
# ============================================================
if __name__ == "__main__":
    # exercicio1_canais_e_histograma()
    # exercicio2_segmentacao_arroz_feijao()
    # exercicio3_segmentacao_bolinhas()
    pass
