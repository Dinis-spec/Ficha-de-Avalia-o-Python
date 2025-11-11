INFANTIL_A_MIN = 5
INFANTIL_A_MAX = 7

INFANTIL_B_MIN = 8
INFANTIL_B_MAX = 11

JUVENIL_A_MIN = 12
JUVENIL_A_MAX = 13

JUVENIL_B_MIN = 14
JUVENIL_B_MAX = 17

ADULTO_MIN = 18

idade = int(input("Identifique a sua idade: "))

match idade:
    case 5|6|7:
        Categoria = "Infantil A"
    case 8|9|10|11:
        Categoria = "Infantil B"
    case 12|13:
        Categoria = "Juvenil A"
    case 14|15|16|17:
        Categoria = "Juvenil B"
    case 18:
        Categoria = "Adultos"

print("A sua idade é {} qualificada como {}." .format(idade,Categoria))
