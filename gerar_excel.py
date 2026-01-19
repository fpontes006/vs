import pandas as pd

# Aqui estão os dados que criamos acima
# Estamos criando uma lista de dicionários. É como se fosse uma tabela na memória.
dados_dos_posts = [
    {
        "conteudo": "Você sabia que é possível controlar o navegador com Python? \nHoje criei meu primeiro bot usando Selenium. A sensação de ver o código abrindo o site, logando e navegando sozinho é incrível.\nA automação não é sobre preguiça, é sobre eficiência. Um passo de cada vez!\n#python #selenium #automação #dados #junioranalyst"
    },
    {
        "conteudo": "Planilhas são ótimas, mas Python é outro nível. \nEstou aprendendo a integrar o Excel com scripts de automação. Em vez de copiar e colar manualmente, agora meu código lê os dados brutos e transforma em informação útil.\nMenos trabalho manual, mais tempo para análise estratégica.\n#dataanalytics #pandas #excel #produtividade"
    },
    {
        "conteudo": "O erro é o melhor professor. \nPassei horas tentando resolver um bug no meu código hoje. A mensagem 'Element Not Found' virou meu pesadelo, mas me ensinou sobre XPATH e estrutura HTML.\nA vida de um Analista de Dados é 80% resolvendo problemas e 20% codando. Seguimos evoluindo!\n#vidadedev #programação #resiliencia #aprendizado"
    },
    {
        "conteudo": "Dados sem contexto são apenas números. \nEstou estudando como aplicar minhas automações para resolver problemas reais de negócio. Imagina automatizar aquele relatório diário que gasta 1 hora da equipe?\nA meta é gerar valor, não apenas código.\n#businessintelligence #carreira #insights #inovação"
    },
    {
        "conteudo": "Sextou com código rodando! \nEssa semana foi intensa de aprendizado em Python e Automação. Saí do zero para um robô funcional que me ajuda nas tarefas diárias.\nA melhor parte da jornada de dados é que sempre tem algo novo para aprender. Bom fim de semana, rede!\n#sextou #conquistas #desenvolvimento #tech"
    }
]

# Transformando a lista em um DataFrame (Tabela do Pandas)
df_posts = pd.DataFrame(dados_dos_posts)

# Salvando em Excel
# index=False serve para não salvar aquela coluna de números 0, 1, 2, 3...
print("Criando o arquivo posts.xlsx...")
df_posts.to_excel("posts.xlsx", index=False)

print("✅ Arquivo criado com sucesso! Agora seu robô tem combustível para 5 dias.")