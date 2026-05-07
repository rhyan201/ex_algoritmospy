#Primeiro Programa
print("Hello world")

#Segundo programa
idade = int(input("Digite sua idade: "))
print("A sua idade é:", idade)

#Terceiro programa
n1 = int(input("Digite o primeiro número: "))
n2 = int(input("Digite o segundo número: "))

soma = n1+n2
div = n1/n2
mult = n1*n2
sub = n1-n2

print("O resultado é: Soma =",soma, ", Subtração:",sub, ", Multiplicação:",mult, ", Divisão:", div)

#Quarto programa:

idade = int(input("Digite sua idade: "))

if idade >= 18:
     print("Você é maior de idade!")
else:
    print("Você é menor de idade!")

#exercicio 1

n1 = float(input("Digite a primeira nota:"))
n2 = float(input("Digite a segunda nota:"))

media = (n1+n2)/2

print("A média da nota é:", media)

#exercicio 2

preco = float(input("Digite o valor do produto:"))
desconto = float(input("Digite o valor de desconto (em porcentagem):"))

valordesconto = (preco*desconto/100)
valortotal = (preco-valordesconto)

print(valortotal)


#exercicio 3 "par ou impar"

numero = int(input("Digite o seu número:"))
calc = numero/2

if calc % 1:
    print("O número é impar")
else:
    print("O número é par")

#exercicio 4 "escreva em python"
#R: B) print()

#execicio 5
#R: D) int()

#exercicio 6
#R: A) Através da Identação(espaçamento a esquerda)

#exercicio 7
#R: A) /

#exercicio 8
#R: A) ==