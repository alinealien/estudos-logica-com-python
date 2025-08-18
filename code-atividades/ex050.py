# Exercício 50

# Validação de entrada para cálculo de média de notas
def calculate_average(grades):
    return sum(grades) / len(grades)

grades = []

while True:
    try:
        grade = input("Digite uma nota (ou 'sair' para finalizar): ")
        if grade.lower() == 'sair':
            break
        grade = float(grade)
        if 0 <= grade <= 10:
            grades.append(grade)
        else:
            print("A nota deve estar entre 0 e 10.")
    except ValueError:
        print("Por favor, insira um número válido.")

if grades:
    average = calculate_average(grades)
    print(f"A média das notas é: {average:.2f}")
else:
    print("Nenhuma nota foi inserida.")
