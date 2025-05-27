# Variáveis
nome_aluno = "Maria"
idade = 17

# Lista de notas
notas = [8.5, 7.0, 9.2, 6.8]

# Cálculo da média
soma = sum(notas)
quantidade = len(notas)
media = soma / quantidade

# Saída
print(f"Aluno: {nome_aluno}")
print(f"Idade: {idade}")
print(f"Notas: {notas}")
print(f"Média: {media:.2f}")

# Verificando se passou
if media >= 7:
    print("Situação: Aprovado")
else:
    print("Situação: Reprovado")
