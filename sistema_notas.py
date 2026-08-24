def cadastrar_aluno(alunos, nome, notas):
    alunos[nome] = notas


def calcular_media(notas):
    return sum(notas) / len(notas)


def verificar_situacao(media):
    if media >= 7:
        return "Aprovado"
    elif media >= 5:
        return "Recuperação"
    else:
        return "Reprovado"


def gerar_relatorio(alunos):
    relatorio = []

    for nome, notas in alunos.items():
        media = calcular_media(notas)
        situacao = verificar_situacao(media)

        relatorio.append({
            "nome": nome,
            "media": round(media, 2),
            "situacao": situacao
        })

    return relatorio


def exibir_relatorio(alunos):
    relatorio = gerar_relatorio(alunos)

    print("\n--- RELATÓRIO ACADÊMICO ---")

    for aluno in relatorio:
        print(f"Aluno: {aluno['nome']}")
        print(f"Média: {aluno['media']}")
        print(f"Situação: {aluno['situacao']}")
        print("-" * 30)


def executar_sistema():
    alunos = {}

    while True:
        print("\n=== SISTEMA DE GERENCIAMENTO DE NOTAS ===")
        print("1 - Cadastrar aluno")
        print("2 - Exibir relatório")
        print("3 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do aluno: ")

            notas = []
            for i in range(3):
                nota = float(input(f"Digite a {i + 1}ª nota: "))
                notas.append(nota)

            cadastrar_aluno(alunos, nome, notas)
            print("Aluno cadastrado com sucesso.")

        elif opcao == "2":
            if alunos:
                exibir_relatorio(alunos)
            else:
                print("Nenhum aluno cadastrado.")

        elif opcao == "3":
            print("Sistema encerrado.")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    executar_sistema()
