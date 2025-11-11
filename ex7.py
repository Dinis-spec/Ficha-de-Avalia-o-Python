num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

print("--- Operações ---")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

op = int(input("Escolha a operação (1-4): "))

match op:
    case 1:
        resultado = num1 + num2
        print(num1, "+", num2, "=", resultado)
    case 2:
        resultado = num1 - num2
        print(num1, "-", num2, "=", resultado)
    case 3:
        resultado = num1 * num2
        print(num1, "*", num2, "=", resultado)
    case 4:
        if num2 == 0:
            print("Erro: divisão por zero")
        else:
            resultado = num1 / num2
            print(num1, "/", num2, "=", resultado)
    case _:
        print("Operação inválida")
