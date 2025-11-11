Viagem_a_paris = 300
Alojamento =100
Alimentação = 150
Museus = 150

print("Opção 1 - Viagem a Paris")
print("Opção 2 - Viagem a Paris/Alojamento")
print("Opção 3 - Viagem a Paris/Alojamento/Alimentação")
print("Opção 4 - Viagem a Paris/Alojamento/Museus")


Viagem = int(input("Escolha a viagem dejejada :"))

match Viagem :
    case 1:
       total = Viagem_a_paris
    case 2:
        total = Viagem_a_paris + Alojamento 
    case 3:
        total = Viagem_a_paris + Alojamento + Alimentação 
    case 4:
        total = Viagem_a_paris + Museus

print("A sua viagem ficou {} €" .format(total))
    


