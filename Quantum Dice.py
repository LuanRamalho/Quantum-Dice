import dice

for _ in range(5):
    dados = dice.roll("3d20")
    soma = sum(dados)
    print(f"🎲 Dados: {dados} | Soma: {soma}")

input()