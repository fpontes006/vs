import pandas as pd
import random

# --- O ESTOQUE DE PEÇAS (MATRIZ DE CONTEÚDO) ---

# Parte 1: O Gancho (Chama a atenção)
ganchos = [
    " Evolução diária: ",
    " Insight rápido sobre dados: ",
    " Minha jornada com Python: ",
    " Analisando minha carreira: ",
    " Automação na prática: ",
    "Sabia que dados mudam o jogo? ",
    "Mais um dia, mais um código rodando. ",
    "A consistência é o segredo. ",
    "Hoje o aprendizado foi intenso. ",
    "Saindo da zona de conforto! "
]

# Parte 2: O Meio (O que você fez/estudou)
corpos = [
    "Hoje foquei em limpar bases de dados sujas com Pandas. ",
    "Estou aprofundando meus conhecimentos em Web Scraping com Selenium. ",
    "Descobri como automatizar tarefas repetitivas que levavam horas. ",
    "Entendi finalmente a diferença entre listas e dicionários no Python. ",
    "Consegui conectar o Excel com scripts para ganhar produtividade. ",
    "Resolvi um erro de lógica que estava me travando há dias. ",
    "Estudei sobre como contar histórias com dados (Data Storytelling). ",
    "Pratiquei a lógica de programação criando pequenos projetos reais. ",
    "Fiz um script que faz o trabalho chato por mim. ",
    "Revisei conceitos fundamentais de estatística para análise. "
]

# Parte 3: A Conclusão (Moral da história)
conclusoes = [
    "Aos poucos, a complexidade vira rotina.",
    "Cada erro no código é uma lição aprendida.",
    "Melhor feito do que perfeito, o importante é não parar.",
    "A área de dados exige estudo contínuo, e estou adorando.",
    "Quem tem dados tem poder de decisão.",
    "Python não é só código, é resolução de problemas.",
    "Animado para aplicar isso em projetos maiores.",
    "Um passo de cada vez chegamos longe.",
    "Automação é vida!",
    "Bora codar mais um pouco!"
]

# Parte 4: As Hashtags
hashtags_base = "#dados #python #dataanalytics #carreira #tech #junior"

# --- A FÁBRICA (O LOOP DE GERAÇÃO) ---

lista_final = []

# Vamos gerar 50 posts
quantidade_meta = 50

print(f"🏭 Ligando a fábrica para gerar {quantidade_meta} posts...")

for i in range(quantidade_meta):
    # Escolhe um pedaço de cada lista aleatoriamente
    parte1 = random.choice(ganchos)
    parte2 = random.choice(corpos)
    parte3 = random.choice(conclusoes)
    
    # Monta o Frankenstein (Junta tudo)
    post_completo = f"{parte1}\n\n{parte2}\n{parte3}\n\n{hashtags_base}"
    
    # Adiciona na lista final (dicionário para o Pandas entender)
    lista_final.append({"conteudo": post_completo})

# --- O ACABAMENTO (SALVAR EM EXCEL) ---

df = pd.DataFrame(lista_final)

# Remove duplicatas (caso a sorte gere dois posts exatamente iguais)
df = df.drop_duplicates()

print(f" Gerei {len(df)} posts únicos!")

# Salva sobrescrevendo o arquivo antigo
df.to_excel("posts.xlsx", index=False)
print(" Arquivo 'posts.xlsx' atualizado com sucesso!")