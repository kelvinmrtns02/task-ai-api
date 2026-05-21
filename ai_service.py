def analisar_tarefa(titulo: str, descricao: str) -> dict:
    texto = (titulo + " " + descricao).lower()

    # Determina prioridade
    palavras_alta = ["urgente", "prazo", "hoje", "amanhã", "crítico", "importante", "entrega", "reunião"]
    palavras_baixa = ["someday", "ideia", "talvez", "futuramente", "quando possível", "opcional"]

    if any(p in texto for p in palavras_alta):
        prioridade = "alta"
    elif any(p in texto for p in palavras_baixa):
        prioridade = "baixa"
    else:
        prioridade = "média"

    # Determina categoria
    palavras_trabalho = ["trabalho", "cliente", "reunião", "projeto", "entrega", "sprint", "deploy", "api", "sistema", "código"]
    palavras_estudo = ["estudar", "aprender", "curso", "faculdade", "prova", "pesquisar", "ler", "livro"]
    palavras_saude = ["médico", "academia", "exercício", "treino", "remédio", "consulta", "saúde"]

    if any(p in texto for p in palavras_trabalho):
        categoria = "trabalho"
    elif any(p in texto for p in palavras_estudo):
        categoria = "estudo"
    elif any(p in texto for p in palavras_saude):
        categoria = "saúde"
    else:
        categoria = "pessoal"

    # Gera justificativa
    justificativas = {
        ("alta", "trabalho"): "Tarefa profissional com indicadores de urgência.",
        ("alta", "estudo"): "Atividade acadêmica com prazo próximo.",
        ("alta", "saúde"): "Questão de saúde que requer atenção imediata.",
        ("alta", "pessoal"): "Tarefa pessoal urgente.",
        ("média", "trabalho"): "Tarefa profissional sem urgência imediata.",
        ("média", "estudo"): "Atividade de aprendizado de prioridade normal.",
        ("média", "saúde"): "Cuidado com a saúde de rotina.",
        ("média", "pessoal"): "Tarefa pessoal de prioridade moderada.",
        ("baixa", "trabalho"): "Tarefa profissional que pode ser feita quando houver tempo.",
        ("baixa", "estudo"): "Leitura ou estudo complementar sem urgência.",
        ("baixa", "saúde"): "Hábito saudável de longo prazo.",
        ("baixa", "pessoal"): "Ideia ou tarefa pessoal para o futuro.",
    }

    justificativa = justificativas.get((prioridade, categoria), "Tarefa classificada com base no conteúdo.")

    return {
        "prioridade": prioridade,
        "categoria": categoria,
        "justificativa": justificativa
    }