#O usuário informa um número n, e o programa calcula a soma de todos os números de 1 até n usando um laço while.

n = int(input("Digite um número: "))
soma = 0
contador = 1

while contador <= n:
    soma += contador
    contador += 1

print(f"A soma dos {n} primeiros números é: {soma}")

