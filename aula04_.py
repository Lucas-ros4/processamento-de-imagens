"""
Aula 4 - Expansão de Contraste e Equalização de Histograma
Processamento de Imagens - Optativa
"""

import cv2
import numpy
import matplotlib.pyplot as plt


# ============================================================
# EXERCÍCIO 1: Expansão de Contraste (Contrast Stretching)
# ============================================================
def exercicio1_expansao_contraste():
    """
    Expansão de contraste linear por partes.
    Aplica transformação de intensidade para esticar o histograma
    da região [r1, r2] para [0, 255].
    """
    imagem = cv2.imread('carroBaixoContraste.png')
    if imagem is None:
        print("Erro: não foi possível carregar 'carroBaixoContraste.png'")
        return

    pixel = list(range(256))

    # Conversão para cinza (média dos 3 canais)
    imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
    histograma = numpy.zeros(256, dtype=numpy.int64)

    for i in range(imagem.shape[0]):
        for j in range(imagem.shape[1]):
            imagemCinza[i][j] = imagem[i][j].sum() // 3
            histograma[imagemCinza[i][j]] += 1

    # Parâmetros de corte (limites da faixa de interesse)
    r1 = 110
    r2 = 140

    # Aplica expansão de contraste
    imagemExpandida = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

    for i in range(imagem.shape[0]):
        for j in range(imagem.shape[1]):
            r = int(imagemCinza[i][j])

            if r < r1:
                imagemExpandida[i][j] = 0
            elif r > r2:
                imagemExpandida[i][j] = 255
            else:
                imagemExpandida[i][j] = int(255 * ((r - r1) / (r2 - r1)))

    # Histograma da imagem expandida
    histogramaExpandido = numpy.zeros(256, dtype=numpy.int64)
    for i in range(imagemExpandida.shape[0]):
        for j in range(imagemExpandida.shape[1]):
            histogramaExpandido[imagemExpandida[i][j]] += 1

    # Exibição
    cv2.imshow("Imagem Cinza", imagemCinza)
    cv2.imshow("Imagem Expandida", imagemExpandida)

    plt.figure()
    plt.title("Histograma da imagem cinza")
    plt.xlabel("Pixel")
    plt.ylabel("Quantidade")
    plt.bar(pixel, histograma, color='gray')
    plt.show()

    plt.figure()
    plt.title("Histograma da imagem expandida")
    plt.xlabel("Pixel")
    plt.ylabel("Quantidade")
    plt.bar(pixel, histogramaExpandido, color='blue')
    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ============================================================
# EXERCÍCIO 2: Equalização de Histograma
# ============================================================
def exercicio2_equalizacao_histograma():
    """
    Equalização de histograma passo a passo.
    Implementação manual do algoritmo de equalização.
    """
    imagem = cv2.imread('ping.png')
    if imagem is None:
        print("Erro: não foi possível carregar 'ping.png'")
        return

    pixel = list(range(256))
    total_pixels = imagem.shape[0] * imagem.shape[1]

    # Conversão para cinza e histograma
    histograma = numpy.zeros(256, dtype=numpy.int64)
    imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

    for i in range(imagem.shape[0]):
        for j in range(imagem.shape[1]):
            imagemCinza[i][j] = int(imagem[i][j].sum() // 3)
            histograma[imagemCinza[i][j]] += 1

    # Histograma normalizado: Pr(rk) = nk / total_pixels
    histogramaNormalizado = numpy.zeros(256, dtype=numpy.float64)
    for i in range(256):
        histogramaNormalizado[i] = histograma[i] / total_pixels

    # Histograma acumulado normalizado (CDF)
    histogramaAcumuladoNormalizado = numpy.zeros(256, dtype=numpy.float64)
    histogramaAcumuladoNormalizado[0] = histogramaNormalizado[0]
    for i in range(1, 256):
        histogramaAcumuladoNormalizado[i] = histogramaAcumuladoNormalizado[i - 1] + histogramaNormalizado[i]

    # CDF (soma acumulada do histograma original)
    cdf = numpy.zeros(256, dtype=numpy.float64)
    cdf[0] = histograma[0]
    for i in range(1, 256):
        cdf[i] = cdf[i - 1] + histograma[i]

    # Encontra o menor valor não nulo da CDF
    cdf_min = 0
    for i in range(256):
        if cdf[i] > 0:
            cdf_min = cdf[i]
            break

    # Equalização: s = round(((cdf(r) - cdf_min) / (total - cdf_min)) * 255)
    imagemEqualizada = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)

    for i in range(imagem.shape[0]):
        for j in range(imagem.shape[1]):
            r = int(imagemCinza[i][j])
            valor_eq = round(((cdf[r] - cdf_min) / (total_pixels - cdf_min)) * 255)
            imagemEqualizada[i][j] = max(0, min(255, valor_eq))

    # Histograma da imagem equalizada
    histogramaEqualizado = numpy.zeros(256, dtype=numpy.int64)
    for i in range(imagemEqualizada.shape[0]):
        for j in range(imagemEqualizada.shape[1]):
            histogramaEqualizado[imagemEqualizada[i][j]] += 1

    cv2.imshow("Imagem Cinza Original", imagemCinza)
    cv2.imshow("Imagem Equalizada", imagemEqualizada)

    # Plot 1: Histograma original
    plt.figure()
    plt.title("Histograma da imagem cinza")
    plt.xlabel("Pixel (rk)")
    plt.ylabel("Quantidade (nk)")
    plt.bar(pixel, histograma, color='gray')
    plt.show()

    # Plot 2: Histograma normalizado
    plt.figure()
    plt.title("Histograma Normalizado (Original)")
    plt.xlabel("Pixel (rk)")
    plt.ylabel("Pr(rk) - Probabilidade")
    plt.bar(pixel, histogramaNormalizado, color='blue')
    plt.show()

    # Plot 3: Histograma acumulado normalizado (CDF)
    plt.figure()
    plt.title("Histograma Acumulado Normalizado")
    plt.xlabel("Pixel (rk)")
    plt.ylabel("Sk = T(rk)")
    plt.bar(pixel, histogramaAcumuladoNormalizado, color='purple')
    plt.show()

    # Plot 4: Histograma equalizado
    plt.figure()
    plt.title("Histograma da Imagem Equalizada")
    plt.xlabel("Pixel")
    plt.ylabel("Quantidade")
    plt.bar(pixel, histogramaEqualizado, color='green')
    plt.show()

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ============================================================
# EXECUÇÃO
# Descomente o exercício que deseja executar:
# ============================================================
if __name__ == "__main__":
    # exercicio1_expansao_contraste()
    # exercicio2_equalizacao_histograma()
    pass
