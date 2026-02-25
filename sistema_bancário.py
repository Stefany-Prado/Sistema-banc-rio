menu  =  """

[d] Depositário
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo  =  0
limite  =  500
extrato  =  ""
numero_saques  =  0
LIMITE_SAQUES  =  3

while  True :
    opcao = input(menu)
    if opcao == "d":
        valor = int(input("informe o valor que deseja deporitar: "))
        if valor > 0:
            saldo += valor
            extrato += f"depósito: R$ {saldo:.2f}\n"
        else:
            print ("erro na operação, favor inserir um valor válido.")
    elif opcao == "s":
        valor = int(input("informe o valor que deseja sacar: "))
        if valor > saldo:
            print ("saldo insuficiente.")
        elif valor > limite:
             print ("o valor do saque excede o limite.")
        else:
            for i in range (LIMITE_SAQUES):
                if numero_saques < LIMITE_SAQUES:
                    saldo -= valor
                    extrato += f"saque: R$ {saldo:.2f}\n"
                    numero_saques += 1
                else:
                    print ("limite de saques excedido.")
    elif opcao == "e":
        print(f"extrato:\n{extrato}\nsaldo: R$ {saldo:.2f}")
    elif opcao == "q":
        break
    else:
        print ("opção inválida, por favor selecione novamente a operação desejada.") 
        
                    