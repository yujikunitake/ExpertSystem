import sys
from pathlib import Path

# Add the project root to Python path so imports work correctly
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from api.esMenu import APP
from app.vehicle.RuleBaseVehicle import RuleBaseVehicle

class Main:
    def __init__(self):
        self.app = APP("Rule Application")

    def main(self):
        try:
            # RuleBaseVehicle recebe dois parâmetros:
            # o primeiro é nome da base de regras e
            # o segundo é lista de várias presentes na base de regras.
            # Essas variáveis fazem parte dos possíveis objetivos
            brVehicle = RuleBaseVehicle("Qual é o veículo?",
                                      "[tipo_de_veiculo, veiculo]")
            self.app.add_rule_base(brVehicle)
            self.app.menu()
        except Exception as e:
            print("Exception: RuleApp ", str(e))


if __name__ == '__main__':
    Main().main()
