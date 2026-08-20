from functions import *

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