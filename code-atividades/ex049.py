# Exercício 49

# Validação de entrada para números primos
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

try:
    number = int(input("Digite um número inteiro para verificar se é primo: "))
    if is_prime(number):
        print(f"O número {number} é primo.")
    else:
        print(f"O número {number} não é primo.")
except ValueError:
    print("Por favor, insira um número inteiro válido.")
