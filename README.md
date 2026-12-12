# Automação de conteúdo para LinkedIn

Automação em Python para gerar e publicar posts no LinkedIn, com planilha de controle dos conteúdos.

## O que tem aqui

- `fabrica_de_posts.py` — gera variações de posts a partir de temas definidos
- `gerar_excel.py` — monta a planilha `posts.xlsx` com os conteúdos gerados
- `bot_linkedin.py` — automatiza a publicação no LinkedIn com Selenium

## Como rodar

```bash
pip install -r requirements.txt
python gerar_excel.py
python bot_linkedin.py
```

> O perfil do navegador usado pelo Selenium (`perfil_navegador/`) contém sessões e cookies e **não deve ser versionado** — ele está no `.gitignore`. Faça login localmente na primeira execução.

## Stack

Python · Pandas · Selenium · webdriver-manager
