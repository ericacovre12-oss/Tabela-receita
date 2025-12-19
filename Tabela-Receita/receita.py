matriz = []

def ler_dados():
    for dia in range(10):
        linha = []
        for coluna in range(6):
            if coluna == 0:
                valor = float(input(f"Digite o orçamento do dia {dia+1}: "))
            else:
                valor = float(input(f"Digite a despesa número {coluna}: "))
            linha.append(valor)
        matriz.append(linha)

def dias_com_saldo():
    for dia in range(10):
        receita = matriz[dia][0]
        despesas = sum(matriz[dia][1:])
        if receita > despesas:
            print(f"No dia {dia+1}, o saldo foi positivo.")

def media_despesa(coluna):
    total = sum(matriz[dia][coluna] for dia in range(10))
    return total / 10

ler_dados()
print("\nDias com saldo positivo:")
dias_com_saldo()

coluna = int(input("\nDigite o número da despesa (1 a 5) para calcular a média: "))
media = media_despesa(coluna)
print(f"A média de gastos com a despesa número {coluna} é: {media:.2f}")