from funcoes import estacionar_veiculo, retirar_veiculo
def Menu():
    print('1 - Estacionar veiculo')
    print('2 - Retirar o veiculo e pagamento')
    escolha = int(input('Escolha sua opção: '))
    if escolha == 1:
        estacionar_veiculo()
    elif escolha == 2:
        retirar_veiculo()
    
    
Menu()

