import json
from datetime import datetime
from pathlib import Path

ARQUIVO = Path(__file__).with_name("escalacao.json")


jogadores = {
    "Goleiro": [
        "Dida",
        "Gianluigi Donnarumma",
        "Sebastiano Rossi",
        "Christian Abbiati",
        "Lorenzo Buffon"
    ],

    "Zagueiro": [
        "Franco Baresi",
        "Paolo Maldini",
        "Alessandro Nesta",
        "Thiago Silva",
        "Alessandro Costacurta",
        "Marcel Desailly",
        "Jaap Stam",
        "Leonardo Bonucci",
        "Fikayo Tomori",
        "Roque Júnior"
    ],

    "Lateral Esquerdo": [
        "Paolo Maldini",
        "Theo Hernandez",
        "Serginho",
        "Luca Antonini",
        "Kakhaber Kaladze"
    ],

    "Lateral Direito": [
        "Cafu",
        "Massimo Oddo",
        "Gianluca Zambrotta",
        "Christian Panucci",
        "Ignazio Abate"
    ],

    "Volante": [
        "Frank Rijkaard",
        "Marcel Desailly",
        "Gennaro Gattuso",
        "Massimo Ambrosini",
        "Demetrio Albertini"
    ],

    "Meio-campo": [
        "Clarence Seedorf",
        "Andrea Pirlo",
        "Carlo Ancelotti",
        "Gianni Rivera",
        "Zvonimir Boban"
    ],

    "Meia Direita": [
        "Roberto Donadoni",
        "David Beckham",
        "Dejan Savicevic",
        "Kaka",
        "George Weah"
    ],

    "Meia Esquerda": [
        "Ronaldinho Gaucho",
        "Rivaldo",
        "Leonardo",
        "Serginho",
        "Rafael Leao"
    ],

    "Meia Atacante": [
        "Kaka",
        "Gianni Rivera",
        "Ruud Gullit",
        "Manuel Rui Costa",
        "Ronaldinho Gaucho"
    ],

    "Ponta Direita": [
        "George Weah",
        "Dejan Savicevic",
        "Roberto Donadoni",
        "Alexandre Pato",
        "David Beckham"
    ],

    "Ponta Esquerda": [
        "Rafael Leao",
        "Ronaldinho Gaucho",
        "Rivaldo",
        "Robinho",
        "Serginho"
    ],

    "Centroavante": [
        "Marco van Basten",
        "Andriy Shevchenko",
        "Gunnar Nordahl",
        "Filippo Inzaghi",
        "George Weah",
        "Zlatan Ibrahimovic",
        "Ronaldo Nazario",
        "Jose Altafini",
        "Oliver Bierhoff",
        "Alexandre Pato"
    ]
}


formacoes = {
    "1": {
        "nome": "4-3-3",
        "posicoes": [
            "Goleiro",
            "Lateral Direito",
            "Zagueiro",
            "Zagueiro",
            "Lateral Esquerdo",
            "Volante",
            "Meio-campo",
            "Meio-campo",
            "Ponta Direita",
            "Centroavante",
            "Ponta Esquerda"
        ]
    },

    "2": {
        "nome": "4-2-3-1",
        "posicoes": [
            "Goleiro",
            "Lateral Direito",
            "Zagueiro",
            "Zagueiro",
            "Lateral Esquerdo",
            "Volante",
            "Volante",
            "Ponta Direita",
            "Meia Atacante",
            "Ponta Esquerda",
            "Centroavante"
        ]
    },

    "3": {
        "nome": "4-4-2",
        "posicoes": [
            "Goleiro",
            "Lateral Direito",
            "Zagueiro",
            "Zagueiro",
            "Lateral Esquerdo",
            "Meia Direita",
            "Meio-campo",
            "Meio-campo",
            "Meia Esquerda",
            "Centroavante",
            "Centroavante"
        ]
    },

    "4": {
        "nome": "4-1-4-1",
        "posicoes": [
            "Goleiro",
            "Lateral Direito",
            "Zagueiro",
            "Zagueiro",
            "Lateral Esquerdo",
            "Volante",
            "Meia Direita",
            "Meio-campo",
            "Meio-campo",
            "Meia Esquerda",
            "Centroavante"
        ]
    },

    "5": {
        "nome": "3-4-1-2",
        "posicoes": [
            "Goleiro",
            "Zagueiro",
            "Zagueiro",
            "Zagueiro",
            "Lateral Direito",
            "Lateral Esquerdo",
            "Meio-campo",
            "Meio-campo",
            "Meia Atacante",
            "Centroavante",
            "Centroavante"
        ]
    }
}


# Leitura do arquivo JSON
def carregar_escalacoes():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)

            if isinstance(dados, list):
                return dados

            return []

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Erro: arquivo de escalações inválido.")
        return []


# Escrita no arquivo JSON
def salvar_escalacao(escalacao):
    historico = carregar_escalacoes()

    historico.append(escalacao)

    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(
            historico,
            arquivo,
            indent=4,
            ensure_ascii=False
        )

    print("\nEscalação salva com sucesso!")


# Escolha da formação
def escolher_formacao():
    print("\n========== FORMAÇÕES ==========")

    for codigo, formacao in formacoes.items():
        print(f"{codigo} - {formacao['nome']}")

    while True:
        escolha = input("\nEscolha a formação: ")

        if escolha in formacoes:
            return formacoes[escolha]

        print("Opção inválida! Tente novamente.")


# Escolha dos jogadores
def escolher_jogador(posicao, escolhidos):
    disponiveis = []

    for jogador in jogadores[posicao]:
        if jogador not in escolhidos:
            disponiveis.append(jogador)

    print(f"\n========== {posicao.upper()} ==========")

    for indice, jogador in enumerate(disponiveis, start=1):
        print(f"{indice} - {jogador}")

    while True:
        try:
            escolha = int(input("\nEscolha o jogador: "))

            if 1 <= escolha <= len(disponiveis):
                selecionado = disponiveis[escolha - 1]
                escolhidos.append(selecionado)
                return selecionado

            print("Número inválido! Tente novamente.")

        except ValueError:
            print("Digite apenas números.")


# Montagem da escalação
def montar_escalacao(formacao):
    escolhidos = []
    escalação = []

    print(f"\nMontando formação {formacao['nome']}...")

    for posicao in formacao["posicoes"]:
        jogador = escolher_jogador(posicao, escolhidos)

        escalação.append({
            "posicao": posicao,
            "jogador": jogador
        })

    return {
        "formacao": formacao["nome"],
        "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "jogadores": escalação
    }


# Exibição da escalação
def mostrar_escalacao(escalacao):
    print("\n========== MILAN ALL TIME XI ==========")
    print(f"Formação: {escalacao['formacao']}")
    print(f"Data: {escalacao['data']}")

    print("\n========== ESCALAÇÃO ==========")

    for item in escalacao["jogadores"]:
        print(f"{item['posicao']:<20} | {item['jogador']}")

    print("========================================")


# Consulta das escalações salvas
def consultar_escalacoes():
    historico = carregar_escalacoes()

    if not historico:
        print("\nNenhuma escalação foi encontrada.")
        return

    print("\n========== ESCALAÇÕES SALVAS ==========")

    for indice, escalacao in enumerate(historico, start=1):
        print(f"\nEscalação {indice}")
        print(f"Formação: {escalacao['formacao']}")
        print(f"Data: {escalacao['data']}")

        for item in escalacao["jogadores"]:
            print(f"{item['posicao']:<20} | {item['jogador']}")


# Menu principal
def menu():
    while True:
        print("\n========== MILAN ALL TIME XI ==========")
        print("1 - Montar escalação")
        print("2 - Consultar escalações salvas")
        print("0 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":
            formacao = escolher_formacao()

            escalacao = montar_escalacao(formacao)

            mostrar_escalacao(escalacao)

            salvar_escalacao(escalacao)

        elif opcao == "2":
            consultar_escalacoes()

        elif opcao == "0":
            print("\nObrigado por jogar!")
            break

        else:
            print("\nOpção inválida! Tente novamente.")


menu()
