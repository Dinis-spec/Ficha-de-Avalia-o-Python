Letra = input("Escreva uma letra a ou b : ")

match Letra:
    case 'a':
        print("A")
    case 'b':
        print("B")
    case _:
        print("Letra invalida")

