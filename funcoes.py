import json
from veiculos import Veiculo

ARQUIVO_VEICULOS = "veiculos.json"

def carregar_veiculos():
    try:
        with open(ARQUIVO_VEICULOS, "r") as f:
            dados = json.load(f)
            return [Veiculo.from_dict(v) for v in dados]
    except FileNotFoundError:
        return []

def salvar_veiculos(veiculos):
    with open(ARQUIVO_VEICULOS, "w") as f:
        json.dump([v.to_dict() for v in veiculos], f, indent=4)

def estacionar_veiculo():
    veiculos_estacionados = carregar_veiculos()

    print("Escolha o tipo de veículo:")
    print("1 - Carro\n2 - Moto\n3 - Caminhão")
    tipo_de_veiculo = int(input("Digite o número do tipo: "))

    modelo = input("Modelo do veículo: ")
    placa = input("Placa do veículo: ").upper()

    if tipo_de_veiculo == 1:
        hora, diaria, tipo_nome = 10, 25, "Carro"
    elif tipo_de_veiculo == 2:
        hora, diaria, tipo_nome = 5, 20, "Moto"
    elif tipo_de_veiculo == 3:
        hora, diaria, tipo_nome = 15, 40, "Caminhão"
    else:
        print("Tipo inválido!")
        return

    veiculo = Veiculo(modelo, placa, tipo_nome, hora, diaria)
    veiculos_estacionados.append(veiculo)
    salvar_veiculos(veiculos_estacionados)

    print(f"Veículo {placa} ({tipo_nome}) estacionado às {veiculo.horario_entrada}")
    print(f"Valor da hora: R${hora}, diária: R${veiculo.get_preco_diaria()}")


def retirar_veiculo():
    veiculos_estacionados = carregar_veiculos()
    achar_placa = input("Digite a placa do veículo: ")

    for veiculo in veiculos_estacionados:
        if veiculo.placa.upper() == achar_placa.upper():

            horas = float(input("Quantidade de horas que o veículo ficou estacionado: "))


            pgrec = veiculo._preco_hora * horas
            print(f"Pagamento recomendado: R${pgrec:.2f}")

            cf = input("O pagamento foi realizado? [S/N]: ").upper()
            if cf == "S":
                veiculos_estacionados.remove(veiculo)
                salvar_veiculos(veiculos_estacionados)
                print("Veículo retirado!")
            else:
                print("Precisa que o pagamento seja feito antes da retirada!")
            break
    else:
        print("Veículo não encontrado!")

