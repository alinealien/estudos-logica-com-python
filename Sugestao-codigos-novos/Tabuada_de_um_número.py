#O programa pede um número ao usuário e exibe sua tabuada do 1 ao 10.

num = int(input("Digite um número para ver a tabuada: "))

print(f"Tabuada do {num}:")
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
