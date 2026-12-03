def calcular_frete(peso):
    if peso <= 0:
        raise ValueError("O peso deve ser maior que zero")

    if peso <= 1:
        return 10.0

    return 10.0 + (peso - 1) * 5.0