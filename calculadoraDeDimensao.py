import math


def calcular_volume(comprimento, largura, altura):
    """Retorna o volume em cm³ para medidas em centímetros."""
    for medida in (comprimento, largura, altura):
        if type(medida) not in (int, float) or medida < 0:
            raise ValueError("As medidas devem ser números não negativos.")
        if isinstance(medida, float) and not math.isfinite(medida):
            raise ValueError("As medidas devem ser finitas.")
    return comprimento * largura * altura


if __name__ == "__main__":
    volume = calcular_volume(12, 14, 20)
    print(f"O volume da caixa retangular é: {volume} cm³")
