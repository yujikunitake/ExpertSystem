# ExpertSystem — classificação de veículos

Trabalho da disciplina **Engenharia do Conhecimento**: motor de regras em Python com encadeamento **progressivo** e **regressivo**, usando o framework da semana 3 (menu numérico, variáveis, `BooleanRuleBase`).

A base ativa é de **veículos** (`RuleBaseVehicle`): nove regras que derivam `tipo_de_veiculo` (velocípede / automotivo) e depois o `veiculo` concreto (bicicleta, sedan, `veiculoEsporteUtilitario`, etc.) a partir de rodas, motor, tamanho e portas.

## Como rodar

Precisa de **Python 3.11+**.

Na raiz do repositório:

```bash
uv run python app/vehicle/Main.py
```

Se não usar `uv`, rode o mesmo comando com o interpretador que preferir; o `Main.py` ajusta o `sys.path` para achar o pacote `api` e `app`.

## Uso rápido do menu

1. Carrega a base de regras  
2. Mostra as regras  
3. Carrega variáveis do exemplo de **forward chaining**  
4. Executa forward  
5. Carrega variáveis do exemplo de **backward chaining**  
6. Executa backward — o sistema pede o nome da variável objetivo; use `tipo_de_veiculo` ou `veiculo` (como na string passada no `Main`)  
7. Reset  

Tudo é via terminal (`input()`), sem interface gráfica.

## Estrutura

- `api/` — motor genérico (regras, cláusulas, menu)  
- `app/vehicle/Main.py` — ponto de entrada da atividade  
- `app/vehicle/RuleBaseVehicle.py` — regras e demos de variáveis iniciais  
