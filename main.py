def calcular_energia(velocidade):
    if velocidade < 3:
        return 0
    if velocidade > 25:
        return 500
    return (velocidade ** 3) / 10

def simular_dia(ventos, capacidade_bateria):
    energia_total = 0
    bateria = 0
    deficit_horas = []
    for i, v in enumerate(ventos):
        gerado = calcular_energia(v)
        energia_total += gerado
        consumo = 100
        if gerado >= consumo:
            excedente = gerado - consumo
            bateria += excedente * 0.85
        else:
            deficit_horas.append(i)
            bateria -= (consumo - gerado)
        if bateria > capacidade_bateria:
            bateria = capacidade_bateria
    return energia_total, bateria, deficit_horas

ventos = [5, 10, 15, 20, 25, 30, 22, 18, 12, 8, 4, 2, 1, 3, 6, 9, 14, 19, 24, 28, 20, 15, 10, 5]
capacidade = 5000

energia, bateria_final, deficits = simular_dia(ventos, capacidade)
print(f"Energia total: {energia} Wh")
print(f"Bateria final: {bateria_final} Wh")
print(f"Horas com déficit: {deficits}")