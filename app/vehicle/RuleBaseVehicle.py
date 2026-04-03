from api.esBooleanRuleBase import BooleanRuleBase
from api.esRuleVariable import RuleVariable
from api.esCondition import Condition
from api.esRule import Rule
from api.esClause import Clause

class RuleBaseVehicle:
    def __init__(self, nome, goals_list):
        self.br = BooleanRuleBase(nome)
        self.goals_list = goals_list

    def get_goal_list(self):
        return self.goals_list

    def create(self):
        numero_de_rodas = RuleVariable(self.br, "numero_de_rodas")
        numero_de_rodas.set_labels("2 3 4")
        numero_de_rodas.set_prompt_text("Quantas rodas o veículo possui {2 3 4} ?")

        tipo_de_veiculo = RuleVariable(self.br, "tipo_de_veiculo")
        tipo_de_veiculo.set_labels("velocipede automotivo")
        tipo_de_veiculo.set_prompt_text(
            "Que tipo de veículo é esse {velocipede  automotivo} ?")

        motor = RuleVariable(self.br, "motor")
        motor.set_labels("sim nao")
        motor.set_prompt_text("O veículo tem um motor {sim nao} ?")

        veiculo = RuleVariable(self.br, "veiculo")
        veiculo.set_labels(
            "bicicleta triciclo motocicleta carroEsporte sedan minivan veiculoEsporteUtilitario")
        veiculo.set_prompt_text(
            "Que tipo de veículo é esse {bicicleta triciclo motocicleta carroEsporte sedan minivan} ?")

        tamanho = RuleVariable(self.br, "tamanho")
        tamanho.set_labels("pequeno medio grande")
        tamanho.set_prompt_text("Qual o tamanho do veículo {pequeno medio grande} ?")

        numero_de_portas = RuleVariable(self.br, "numero_de_portas")
        numero_de_portas.set_labels("2 3 4")
        numero_de_portas.set_prompt_text("Quantas portas o veículo tem {2 3 4} ?")

        c_equals = Condition("=")
        c_more_then = Condition(">")
        c_less_than = Condition("<")

        # Velocípede
        Regra01 = Rule(self.br, "Regra 01",
                       [Clause(numero_de_rodas, c_less_than, "4")],
                       Clause(tipo_de_veiculo, c_equals, "velocipede"))

        # Automotivo
        Regra02 = Rule(self.br, "Regra 02",
                       [Clause(numero_de_rodas, c_equals, "4"),
                        Clause(motor, c_equals, "sim")],
                       Clause(tipo_de_veiculo, c_equals, "automotivo"))

        # Bicicleta
        Regra03 = Rule(self.br, "Regra 03",
                       [Clause(tipo_de_veiculo, c_equals, "velocipede"),
                        Clause(numero_de_rodas, c_equals, "2"),
                        Clause(motor, c_equals, "nao")],
                       Clause(veiculo, c_equals, "bicicleta"))

        # Triciclo
        Regra04 = Rule(self.br, "Regra 04",
                       [Clause(tipo_de_veiculo, c_equals, "velocipede"),
                        Clause(numero_de_rodas, c_equals, "3"),
                        Clause(motor, c_equals, "nao")],
                       Clause(veiculo, c_equals, "triciclo"))

        # Motocicleta
        Regra05 = Rule(self.br, "Regra 05",
                       [Clause(tipo_de_veiculo, c_equals, "velocipede"),
                        Clause(numero_de_rodas, c_equals, "2"),
                        Clause(motor, c_equals, "sim")],
                       Clause(veiculo, c_equals, "motocicleta"))

        # Sports Car
        Regra06 = Rule(self.br, "Regra 06",
                       [Clause(tipo_de_veiculo, c_equals, "automotivo"),
                        Clause(tamanho, c_equals, "medio"),
                        Clause(numero_de_portas, c_equals, "2")],
                       Clause(veiculo, c_equals, "carroEsporte"))

        # Sedan
        Regra07 = Rule(self.br, "Regra 07",
                       [Clause(tipo_de_veiculo, c_equals, "automotivo"),
                        Clause(tamanho, c_equals, "medio"),
                        Clause(numero_de_portas, c_equals, "4")],
                       Clause(veiculo, c_equals, "sedan"))
        # Minivan
        Regra08 = Rule(self.br, "Regra 08",
                       [Clause(tipo_de_veiculo, c_equals, "automotivo"),
                        Clause(tamanho, c_equals, "medio"),
                        Clause(numero_de_portas, c_equals, "3")],
                       Clause(veiculo, c_equals, "minivan"))
        
        # SUV (veículo esporte utilitário)
        Regra09 = Rule(self.br, "Regra 09",
                       [Clause(tipo_de_veiculo, c_equals, "automotivo"),
                        Clause(tamanho, c_equals, "grande"),
                        Clause(numero_de_portas, c_equals, "4")],
                       Clause(veiculo, c_equals, "veiculoEsporteUtilitario"))
        return self.br

    def demo_fc(self, LOG):
        LOG.append(
            " --- Ajustando valores para Veículo para demo ForwardChain ---")
        self.br.set_variable_value("veiculo", None)
        self.br.set_variable_value("tipo_de_veiculo", None)
        self.br.set_variable_value("tamanho", "grande")
        self.br.set_variable_value("numero_de_rodas", "4")
        self.br.set_variable_value("numero_de_portas", "4")
        self.br.set_variable_value("motor", "sim")
        self.br.display_variables(LOG)

    def demo_bc(self, LOG):
        LOG.append(
            " --- Ajustando valores para Veículo para demo BackwardChain ---")
        self.br.set_variable_value("veiculo", None)
        self.br.set_variable_value("tipo_de_veiculo", None)
        self.br.set_variable_value("tamanho", None)
        self.br.set_variable_value("numero_de_rodas", "4")
        self.br.set_variable_value("numero_de_portas", None)
        self.br.set_variable_value("motor", "sim")
        self.br.display_variables(LOG)
