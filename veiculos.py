from datetime import datetime

class Veiculo:
    def __init__(self, modelo, placa, tipo, preco_hora, preco_diaria, horario_entrada=None):
        self.modelo = modelo
        self.placa = placa
        self.tipo = tipo
        self._preco_hora = preco_hora
        self.__preco_diaria = preco_diaria
        self.horario_entrada = horario_entrada or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_preco_diaria(self):
        return self.__preco_diaria

    def set_preco_diaria(self, nova_diaria):
        if nova_diaria > 0:
            self.__preco_diaria = nova_diaria
        else:
            print("Valor inválido!")

    def to_dict(self):
        return {
            "modelo": self.modelo,
            "placa": self.placa,
            "tipo": self.tipo,
            "preco_hora": self._preco_hora,
            "preco_diaria": self.__preco_diaria,
            "horario_entrada": self.horario_entrada
        }

    @staticmethod
    def from_dict(data):
        return Veiculo(
            data["modelo"],
            data["placa"],
            data["tipo"],
            data["preco_hora"],
            data["preco_diaria"],
            data.get("horario_entrada")
        )
