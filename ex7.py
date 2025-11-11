nº1 = float(input("Digite o primeiro numero : "))
nº2 = float(input("Digite o segundo numero : "))

print("[1] Soma")
print("[2] Subtração")
print("[3] Multiplicação")
print("[4] Divisão")


opcao = int(input("Digite a escolha : "))

match opcao:
    case 1:
        resultado = nº1 + nº2
    case 2:
        resultado = nº1 - nº2
    case 3:
        resultado = nº1 * nº2
    case 4:
        resultado = nº1 / nº2

print("A valor dos numeros foi de {}" .format(resultado))
	
