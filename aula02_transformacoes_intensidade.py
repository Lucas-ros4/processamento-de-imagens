"""
Aula 2 - Transformações de Intensidade (Lineares e Não-Lineares)
Processamento de Imagens - Optativa
"""

import cv2
import numpy
import matplotlib.pyplot as plt


def carregar_cinza(caminho):
    """Carrega imagem e converte para tons de cinza manualmente."""
    imagem = cv2.imread(caminho)
    if imagem is None:
        raise FileNotFoundError(f"Imagem não encontrada: {caminho}")

    imagemCinza = numpy.zeros((imagem.shape[0], imagem.shape[1]), dtype=numpy.uint8)
    for i in range(imagem.shape[0]):
        for j in range(imagem.shape[1]):
            imagemCinza[i][j] = imagem[i][j].sum() // 3
    return imagem, imagemCinza


def plot_transformacao(titulo, funcoes, labels):
    """Plota as funções de transformação de intensidade."""
    pixel = list(range(256))
    plt.figure()
    for func, label in zip(funcoes, labels):
        plt.plot(pixel, [func(i) for i in pixel], label=label)
    plt.xlim(0, 255)
    plt.ylim(0, 255)
    plt.xlabel("r")
    plt.ylabel("s")
    plt.title(titulo)
    plt.legend()
    plt.grid()
    plt.show()


# ============================================================
# EXERCÍCIO 1: Transformações Lineares (Contraste e Brilho)
# s = 1.2r  |  s = 2r  |  s = r + 100
# ============================================================
def exercicio1_transformacoes_lineares():
    imagem, imagemCinza = carregar_cinza('arrozFeijao.jpg')

    imagem1 = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
    imagem2 = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
    imagem3 = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

    for i in range(imagemCinza.shape[0]):
        for j in range(imagemCinza.shape[1]):
            r = imagemCinza[i][j]

            s1 = 1.2 * r
            s2 = 2 * r
            s3 = r + 100

            imagem1[i][j] = min(255, int(s1))
            imagem2[i][j] = min(255, int(s2))
            imagem3[i][j] = min(255, int(s3))

    cv2.imshow("Original", imagem)
    cv2.imshow("Cinza", imagemCinza)
    cv2.imshow("s = 1.2r", imagem1)
    cv2.imshow("s = 2r", imagem2)
    cv2.imshow("s = r + 100", imagem3)

    plot_transformacao(
        "Transformações Lineares",
        [lambda i: 1.2 * i, lambda i: 2 * i, lambda i: i + 100],
        ["s = 1.2r", "s = 2r", "s = r + 100"]
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ============================================================
# EXERCÍCIO 2: Inversão de Imagem (Negativo)
# s = 255 - r
# ============================================================
def exercicio2_inversao():
    imagem, imagemCinza = carregar_cinza('arrozFeijao.jpg')

    imagemTransformada = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
    imagemInvertida = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

    for i in range(imagemCinza.shape[0]):
        for j in range(imagemCinza.shape[1]):
            r = imagemCinza[i][j]
            imagemTransformada[i][j] = min(255, int(2 * r))
            imagemInvertida[i][j] = 255 - r

    cv2.imshow("Original", imagem)
    cv2.imshow("Cinza", imagemCinza)
    cv2.imshow("Transformada (2r)", imagemTransformada)
    cv2.imshow("Invertida (255-r)", imagemInvertida)

    plot_transformacao(
        "Inversão de Intensidade",
        [lambda i: 255 - i],
        ["s = 255 - r"]
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ============================================================
# EXERCÍCIO 3: Transformações Não-Lineares
# Parabólica: s = 255 * (r/255)^2
# Senoidal: s = 127.5 + 127.5 * sin(2πr / 255)
# ============================================================
def exercicio3_transformacoes_nao_lineares():
    imagem, imagemCinza = carregar_cinza('arrozFeijao.jpg')

    parabolica = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)
    imagemSeno = numpy.zeros(imagemCinza.shape, dtype=numpy.uint8)

    for i in range(imagemCinza.shape[0]):
        for j in range(imagemCinza.shape[1]):
            r = imagemCinza[i][j]

            s_par = 255 * ((r / 255) ** 2)
            s_sen = 127.5 + 127.5 * numpy.sin((2 * numpy.pi * r) / 255)

            parabolica[i][j] = int(s_par)
            imagemSeno[i][j] = int(s_sen)

    cv2.imshow("Original", imagem)
    cv2.imshow("Cinza", imagemCinza)
    cv2.imshow("Parabolica", parabolica)
    cv2.imshow("Seno", imagemSeno)

    plot_transformacao(
        "Transformações Não-Lineares",
        [
            lambda i: 255 * ((i / 255) ** 2),
            lambda i: 127.5 + 127.5 * numpy.sin((2 * numpy.pi * i) / 255)
        ],
        ["Parabolica", "Seno"]
    )

    cv2.waitKey(0)
    cv2.destroyAllWindows()


# ============================================================
# EXECUÇÃO
# Descomente o exercício que deseja executar:
# ============================================================
if __name__ == "__main__":
    # exercicio1_transformacoes_lineares()
    # exercicio2_inversao()
    # exercicio3_transformacoes_nao_lineares()
    pass
