# Alexandre Davison

import random
from pathlib import Path

PASTA = Path(__file__).parent
CARTAS = PASTA / "cartas"
RANKING = PASTA / "ranking.txt"


def ler_linhas(caminho):
    with open(caminho, "r", encoding="utf-8") as arq:
        return [linha.strip() for linha in arq if linha.strip() != ""]


def ler_temas():
    return [linha.split(";") for linha in ler_linhas(CARTAS / "temas.txt")]


def ler_cartas(nome_arquivo):
    linhas = ler_linhas(CARTAS / nome_arquivo)
    atributos = linhas[0].split(";")
    baralho = []
    for linha in linhas[1:]:
        valores = linha.split(";")
        carta = {"Nome": valores[0]}
        for j in range(1, len(atributos)):
            carta[atributos[j]] = int(valores[j])
        baralho.append(carta)
    return baralho


def ler_ranking():
    if not RANKING.exists():
        return []
    ranking = []
    for linha in ler_linhas(RANKING):
        nome, vitorias = linha.split(";")
        ranking.append([nome, int(vitorias)])
    return ranking


def salvar_vitoria(nome):
    ranking = ler_ranking()
    achou = False
    for jogador in ranking:
        if jogador[0] == nome:
            jogador[1] = jogador[1] + 1
            achou = True
    if not achou:
        ranking.append([nome, 1])

    with open(RANKING, "w", encoding="utf-8") as arq:
        for jogador in ranking:
            arq.write(jogador[0] + ";" + str(jogador[1]) + "\n")


def ordenar_ranking(ranking):
    # bubble sort, do maior para o menor número de vitórias
    for i in range(len(ranking)):
        for j in range(len(ranking) - 1 - i):
            if ranking[j][1] < ranking[j + 1][1]:
                aux = ranking[j]
                ranking[j] = ranking[j + 1]
                ranking[j + 1] = aux
    return ranking


def mostrar_ranking():
    ranking = ordenar_ranking(ler_ranking())
    print("\n--- RANKING ---")
    if len(ranking) == 0:
        print("Ninguém jogou ainda")
        return
    for i in range(len(ranking)):
        print(i + 1, "-", ranking[i][0], "-", ranking[i][1], "vitórias")


def limpar_nome(texto):
    # o ranking separa nome e vitórias com ";", então o nome não pode ter esse caractere
    return texto.replace(";", " ").strip()


def pedir_nome(pergunta):
    while True:
        nome = limpar_nome(input(pergunta))
        if nome != "":
            return nome
        print("Digite um nome")


def escolher_tema():
    temas = ler_temas()
    print("\nTemas:")
    for tema in temas:
        print(tema[0], "-", tema[1])

    while True:
        op = input("Escolha o tema: ")
        for tema in temas:
            if tema[0] == op:
                return tema[2]
        print("Opção inválida")


def mostrar_carta(carta):
    for atributo in carta:
        print(atributo, ":", carta[atributo])


def escolher_atributo(carta, computador):
    atributos = [chave for chave in carta if chave != "Nome"]

    if computador:
        escolha = random.choice(atributos)
        print("Computador escolheu", escolha)
        return escolha

    for i in range(len(atributos)):
        print("Digite", i + 1, "para", atributos[i])

    while True:
        op = input("Atributo: ")
        for i in range(len(atributos)):
            if op == str(i + 1):
                return atributos[i]
        print("Opção inválida")


def distribuir(baralho):
    # cartas alternadas: uma para cada jogador
    return [baralho[0::2], baralho[1::2]]


def jogar(modo):
    nomes = [pedir_nome("Nome do jogador 1: ")]
    if modo == 1:
        nomes.append("Computador")
    else:
        nomes.append(pedir_nome("Nome do jogador 2: "))

    baralho = ler_cartas(escolher_tema())
    random.shuffle(baralho)
    maos = distribuir(baralho)

    monte_espera = []
    vez = 0
    rodada = 1

    while len(maos[0]) > 0 and len(maos[1]) > 0:
        print("\nRodada", rodada)
        outro = 1 - vez
        carta1 = maos[vez].pop(0)
        carta2 = maos[outro].pop(0)

        print("Vez de", nomes[vez])
        mostrar_carta(carta1)
        atributo = escolher_atributo(carta1, modo == 1 and vez == 1)

        print()
        print(nomes[vez], "->", carta1["Nome"], ":", carta1[atributo])
        print(nomes[outro], "->", carta2["Nome"], ":", carta2[atributo])

        if carta1[atributo] == carta2[atributo]:
            print("Empate! As cartas vão para o monte de espera")
            monte_espera += [carta1, carta2]
        else:
            if carta1[atributo] > carta2[atributo]:
                vencedor = vez
            else:
                vencedor = outro
            print(nomes[vencedor], "ganhou a rodada")
            maos[vencedor] += [carta1, carta2] + monte_espera
            monte_espera = []
            vez = vencedor

        rodada = rodada + 1

    if len(maos[0]) == 0 and len(maos[1]) == 0:
        print("\nFim de jogo! Empate")
        return None

    if len(maos[0]) > 0:
        ganhador = 0
    else:
        ganhador = 1
    maos[ganhador] += monte_espera

    print("\nFim de jogo!", nomes[ganhador], "ganhou com", len(maos[ganhador]), "cartas")
    salvar_vitoria(nomes[ganhador])
    return nomes[ganhador]


def main():
    while True:
        print("\n=== SUPER TRUNFO ===")
        print("1 - Contra o computador")
        print("2 - Dois jogadores")
        print("3 - Ver ranking")
        print("4 - Sair")
        op = input("Opção: ")

        if op == "1":
            jogar(1)
        elif op == "2":
            jogar(2)
        elif op == "3":
            mostrar_ranking()
        elif op == "4":
            break
        else:
            print("Opção inválida")


if __name__ == "__main__":
    main()
