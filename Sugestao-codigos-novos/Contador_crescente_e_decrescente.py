#O programa solicita um número ao usuário e exibe uma contagem crescente de 1 até esse número e depois decresce até 1.

num = int(input("Digite um número: "))

print("Contagem Crescente:")
for i in range(1, num + 1):
    print(i, end=" ")

print("\nContagem Decrescente:")
for i in range(num, 0, -1):
    print(i, end=" ")
