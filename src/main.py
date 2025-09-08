# ----------------------------------------------------
# Sistema Especialista - Avaliação de Crédito Bancário
# Aluno: João Vitor Pires de Souza
# RA: 2023014293
# -----------------------------------------

def sistema_avaliacao_credito():
    pontuacao_total = 0
    # Variável que acumula a pontuação obtida pelo usuário conforme suas respostas.

    explicacao = []
    # Lista que armazena explicações sobre cada fator que contribuiu para a pontuação final.

    print("\n--- Sistema de Avaliação de Crédito Bancário ---\n")
    # Exibe um cabeçalho de apresentação do sistema no console.

    # 1. Idade
    idade = int(input("Qual sua idade? "))
    # Pergunta a idade do usuário e converte a resposta em número inteiro.

    if idade < 18:
        # Caso a idade seja menor que 18 anos, o crédito é automaticamente rejeitado.

        explicacao.append("Rejeição automática: menor de idade.")
        # Registra o motivo da rejeição na lista de explicações.

        resultado = "REJEITADO"
        # Define o resultado como rejeitado.

        print("\nPontuação final:", pontuacao_total)
        # Exibe a pontuação acumulada até o momento (que será zero).

        print(">>> Resultado da análise de crédito:", resultado)
        # Mostra o resultado final da análise.

        print("\n--- Fatores considerados na decisão ---")
        # Exibe o título da lista de fatores.

        for regra in explicacao:
            print("-", regra)
        # Percorre a lista de explicações e exibe cada motivo.
        
        return
        # Interrompe a execução, pois não é necessário continuar perguntando.

    elif idade <= 60:
        # Caso a idade esteja entre 18 e 60 anos, considera-se faixa ideal.
        pontuacao_total += 10
        explicacao.append("+10 pontos: idade entre 18 e 60 anos")
    else:
        # Caso a idade seja acima de 60 anos, soma-se uma pontuação menor.
        pontuacao_total += 5
        explicacao.append("+5 pontos: idade acima de 60 anos")

    # 2. Dependentes
    dep = input("Você possui dependentes financeiros? (sim/nao) ").strip().lower()
    # Pergunta se o usuário possui dependentes. O .strip().lower() remove espaços extras e padroniza em minúsculo.

    if dep == "sim":
        # Caso possua dependentes, soma menos pontos.
        pontuacao_total += 5
        explicacao.append("+5 pontos: possui dependentes financeiros")
    else:
        # Caso não possua dependentes, soma mais pontos, pois há menor risco financeiro.
        pontuacao_total += 10
        explicacao.append("+10 pontos: não possui dependentes")

    # 3. Imóvel próprio
    imovel = input("Você possui imóvel próprio quitado? (sim/nao) ").strip().lower()
    if imovel == "sim":
        # Ter imóvel quitado aumenta a pontuação.
        pontuacao_total += 15
        explicacao.append("+15 pontos: possui imóvel quitado")

    # 4. Veículo próprio
    veiculo = input("Você possui veículo próprio quitado? (sim/nao) ").strip().lower()
    if veiculo == "sim":
        # Ter veículo quitado também aumenta a pontuação.
        pontuacao_total += 10
        explicacao.append("+10 pontos: possui veículo quitado")

    # 5. Conta no banco
    conta = input("Possui conta corrente no banco há mais de 2 anos? (sim/nao) ").strip().lower()
    if conta == "sim":
        # Ter conta de longa data indica relacionamento estável com o banco.
        pontuacao_total += 10
        explicacao.append("+10 pontos: relacionamento longo com o banco")

    # 6. Cartão de crédito
    cartao = input("Possui cartão de crédito ativo há mais de 1 ano? (sim/nao) ").strip().lower()
    if cartao == "sim":
        # Ter cartão ativo aumenta a pontuação.
        pontuacao_total += 5
        explicacao.append("+5 pontos: cartão de crédito ativo há mais de 1 ano")

    # 7. Score de crédito
    score = int(input("Informe sua pontuação de crédito (score): "))
    # Pergunta o score do usuário e converte para número inteiro.

    if score >= 800:
        # Score muito alto.
        pontuacao_total += 25
        explicacao.append("+25 pontos: score de crédito >= 800")
    elif score >= 700:
        # Score considerado bom.
        pontuacao_total += 15
        explicacao.append("+15 pontos: score entre 700 e 799")
    else:
        # Score baixo.
        pontuacao_total += 5
        explicacao.append("+5 pontos: score abaixo de 700")

    # 8. Renda mensal
    renda = float(input("Qual é a sua renda mensal aproximada (em R$)? "))
    # Pergunta a renda do usuário e converte para número decimal.

    if renda >= 5000:
        pontuacao_total += 25
        explicacao.append("+25 pontos: renda mensal >= 5000")
    elif renda >= 2000:
        pontuacao_total += 15
        explicacao.append("+15 pontos: renda entre 2000 e 4999")
    else:
        pontuacao_total += 5
        explicacao.append("+5 pontos: renda < 2000")

    # 9. Vínculo empregatício
    tempo_emprego = int(input("Qual o seu tempo de vínculo no emprego atual (em meses)? "))
    if tempo_emprego >= 24:
        # Vínculo longo garante mais estabilidade.
        pontuacao_total += 15
        explicacao.append("+15 pontos: vínculo empregatício >= 24 meses")
    elif tempo_emprego >= 6:
        pontuacao_total += 10
        explicacao.append("+10 pontos: vínculo entre 6 e 23 meses")
    else:
        pontuacao_total += 5
        explicacao.append("+5 pontos: vínculo inferior a 6 meses")

    # 10. Declara IR
    ir = input("Você declara imposto de renda anualmente? (sim/nao) ").strip().lower()
    if ir == "sim":
        # Declarar imposto formaliza a renda e aumenta a pontuação.
        pontuacao_total += 10
        explicacao.append("+10 pontos: declara imposto de renda")

    # 11. Dívidas
    dividas = int(input("Qual percentual da sua renda está comprometida com dívidas atuais (%): "))
    if dividas <= 30:
        # Dívidas baixas indicam bom perfil.
        pontuacao_total += 20
        explicacao.append("+20 pontos: dívidas até 30% da renda")
    elif dividas <= 50:
        pontuacao_total += 10
        explicacao.append("+10 pontos: dívidas entre 31% e 50% da renda")
    else:
        # Dívidas acima de 50% não adicionam pontos.
        explicacao.append("+0 pontos: dívidas acima de 50% da renda")

    # 12. Atrasos em contas essenciais
    atraso = input("Você atrasou contas essenciais no último ano? (sim/nao) ").strip().lower()
    if atraso == "sim":
        pontuacao_total -= 10
        explicacao.append("-10 pontos: atraso em contas essenciais")
    else:
        pontuacao_total += 10
        explicacao.append("+10 pontos: sem atrasos em contas essenciais")

    # 13. Nome negativado
    negativado = input("Nos últimos 5 anos, seu nome já ficou negativado? (sim/nao) ").strip().lower()
    if negativado == "sim":
        pontuacao_total -= 20
        explicacao.append("-20 pontos: nome negativado nos últimos 5 anos")
    else:
        pontuacao_total += 15
        explicacao.append("+15 pontos: nunca negativado nos últimos 5 anos")

    # 14. Renegociação de dívidas
    renegociacao = input("Você já entrou em renegociação de dívidas neste banco? (sim/nao) ").strip().lower()
    if renegociacao == "sim":
        pontuacao_total -= 10
        explicacao.append("-10 pontos: já renegociou dívidas neste banco")
    else:
        pontuacao_total += 5
        explicacao.append("+5 pontos: nunca renegociou dívidas no banco")

    # --- Resultado Final ---
    print("\nPontuação final:", pontuacao_total)
    # Exibe a soma total de pontos obtidos.

    if pontuacao_total >= 120:
        resultado = "APROVADO"
        # Aprovação plena do crédito.
    elif pontuacao_total >= 90:
        resultado = "APROVADO CONDICIONADO"
        # Aprovado com restrições (ex: valor menor, juros maiores ou necessidade de garantias).
    elif pontuacao_total >= 60:
        resultado = "ENCAMINHADO PARA ANÁLISE MANUAL"
        # Caso intermediário: o banco decide após revisão mais detalhada.
    else:
        resultado = "REJEITADO"
        # Crédito negado.

    print(">>> Resultado da análise de crédito:", resultado)
    # Exibe o resultado final.

    # Mostrar as regras aplicadas
    print("\n--- Fatores considerados na decisão ---")
    # Imprime o título da seção de fatores.

    for regra in explicacao:
        print("-", regra)
    # Percorre a lista e mostra todos os fatores que influenciaram no cálculo.


# Execução do programa
if __name__ == "__main__":
    sistema_avaliacao_credito()
    # Esse bloco garante que a função seja executada apenas se o arquivo for rodado diretamente,
    # e não quando for importado em outro código.
