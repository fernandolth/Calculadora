import math 

#Soma 

 

def soma(): 

    a = float(input("Digite o primeiro número: ")) 

    b = float(input("Digite o segundo número: ")) 

 

    sm = a + b 

    print(f"A soma é: {sm}") 

 

 

 

#subtração 

def subtração(): 

    a = float(input("Qual é o pimeiro número?")) 

    b = float(input("Qual é o segunfo número?")) 

    sub = (a-b) 

    print("O resultado da subtração é:", sub) 

 

 

#multipicação 

def multiplicação(): 

    a = float(input("Qual é o pimeiro número?")) 

    b = float(input("Qual é o segunfo número?")) 

    mult = (a*b) 

    print("O resultado da multiplicação é", mult) 

 

#divisão 

 

def divisao(): 

    a = float(input("Digite o primeiro número: ")) 

    b = float(input("Digite o segundo número: ")) 

 

    if b != 0: 

        div = a / b 

        print(f"A divisão é: {div}") 

    else: 

        print("Erro: Divisão por zero não é permitida.") 

 

 

#média aritmética 

def media(): 

    n = int(input("Quantos números você quer calcular a média? ")) 

    total = 0 

    for i in range(n): 

        num = float(input(f"  Número {i+1}: ")) 

        total += num 

    print(f"Média: {total / n}") 

  

#segundo grau 

 

def segundo_grau(): 

    a = float(input("Digite o valor de a (coeficiente de x²): ")) 

    b = float(input("Digite o valor de b (coeficiente de x): ")) 

    c = float(input("Digite o valor de c (termo independente): ")) 

    if a == 0: 

        print("Erro: o valor de 'a' não pode ser zero (não seria equação de 2º grau).") 

        return 

    delta = b**2 - 4 * a * c 

    if delta < 0: 

        print("A equação não possui raízes reais (delta negativo).") 

    elif delta == 0: 

        x = -b / (2 * a) 

        print(f"A equação possui uma raiz: x = {x}") 

    else: 

        x1 = (-b + math.sqrt(delta)) / (2 * a) 

        x2 = (-b - math.sqrt(delta)) / (2 * a) 

        print(f"Raízes: x1 = {x1}   x2 = {x2}") 

 

#fatorial 

def fatorial(): 

    n = int(input("Digite um número inteiro positivo: ")) 

    if n < 0: 

        print("Erro: fatorial não existe para números negativos.") 

    else: 

        resultado = math.factorial(n) 

        print(f"{n}! = {resultado}") 

 

#Conversão de unidades 

def conversão(): 

    print("Ecolha o que você quer converter:") 

    print("1 = Quilometros para metros") 

    print("2 = Metros para centímetros") 

    print("3 = Quilogramas para gramas") 

    print("4 = Graus Celsius para Fahrenheit") 

 

    opcao = input("Opção: ") 

    if opcao == "1": 

        a = float(input("Valor em KM: ")) 

        metros = (a * 1000) 

        print(f"O valor em metros é: {metros}m") 

 

    elif opcao == "2": 

        a = float(input("Valor em metros: ")) 

        centimetro = (a * 100) 

        print(f"O valor em centímetros é: {centimetro}cm") 

 

    elif opcao == "3": 

        a = float(input("Valor em Quilogramas: ")) 

        gra = (a *  1000) 

        print(f"O valor em gramas é: {gra}g") 

 

    elif opcao == "4": 

        a = float(input("Temperatura em °C: ")) 

        print(f"{a}°C = {a * 9/5 + 32}°F") 

 

    else: 

        print("Número inválido.") 

 

#tabuada 

 

def tabuada(): 

    num = int(input("Digite um número para ver a tabuada: ")) 

    print(f"Tabuada de {num}:") 

    for i in range(1, 11): 

        print(f"{num} x {i} = {num * i}") 

 

 

#FIBONACCI 

 

def fibonacci(): 

    n = int(input("Quantos termos da sequência de Fibonacci? ")) 

    if n <= 0: 

        print("Digite um número maior que zero.") 

        return 

    sequencia = [] 

    a, b = 0, 1 

    for _ in range(n): 

        sequencia.append(a) 

        a, b = b, a + b 

    print("Sequência:", ", ".join(str(x) for x in sequencia)) 

 

 

def mostrar_menu(): 

    print("\n") 

    print("     CALCULADORA — MENU DE OPÇÕES") 

    print( "=" * 40) 

    print("  1  Soma") 

    print("  2  Subtração") 

    print("  3  Multiplicação") 

    print("  4  Divisão") 

    print("  5  Média") 

    print("  6  Equação do 2º grau") 

    print("  7  Fatorial") 

    print("  8  Sequência de Fibonacci") 

    print("  9  Tabuada") 

    print(" 10  Conversão de unidades") 

    print("  0  Sair") 

    print( "=" * 40) 

 

 

 

while True: 

    mostrar_menu() 

    escolha = input("Digite o número da opção desejada: ") 

 

    print()  

 

    if escolha == "1": 

        soma() 

    elif escolha == "2": 

        subtração() 

    elif escolha == "3": 

        multiplicação() 

    elif escolha == "4": 

        divisao() 

    elif escolha == "5": 

        media() 

    elif escolha == "6": 

        segundo_grau() 

    elif escolha == "7": 

        fatorial() 

    elif escolha == "8": 

        fibonacci() 

    elif escolha == "9": 

        tabuada() 

    elif escolha == "10": 

        conversão() 

    elif escolha == "0": 

        print("Programa encerrado. Até logo!") 

        break   

    else: 

        print("Opção inválida! Digite um número entre 0 e 10.") 

 

    input("\nPressione Enter para voltar ao menu...") 