#O programa verifica se um número fornecido pelo usuário é primo ou não.

num = int(input("Digite um número: "))
eh_primo = True

if num < 2:
    eh_primo = False
else:
    for i in range(2, num):
        if num % i == 0:
            eh_primo = False
            break

if eh_primo:
    print(f"{num} é um número primo.")
else:
    print(f"{num} não é um número primo.")
