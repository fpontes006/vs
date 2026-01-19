import os
import time
import random
import pandas as pd
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# --- Configuração do Navegador ---
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
dir_path = os.getcwd()
profile_path = os.path.join(dir_path, "perfil_navegador")
options.add_argument(f"user-data-dir={profile_path}")

navegador = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# --- Navegação ---
navegador.get("https://www.linkedin.com/feed/")
time.sleep(5)

# --- Abrir Janela de Postagem ---
try:
    botao_post = navegador.find_element(By.XPATH, "//span[text()='Começar publicação']/ancestor::button")
    botao_post.click()
except:
    botao_post = navegador.find_element(By.CLASS_NAME, "share-box-feed-entry__top-bar")
    botao_post.click()

time.sleep(2)

# --- Selecionar Campo de Texto ---
campo_texto = navegador.find_element(By.XPATH, "//div[@role='textbox']")
campo_texto.click()

# --- INTEGRAÇÃO COM EXCEL (AQUI MUDOU) ---
# Lê o arquivo Excel que está na mesma pasta
tabela = pd.read_excel("posts.xlsx")

# Transforma a coluna 'conteudo' em uma lista do Python
banco_de_posts = tabela['conteudo'].tolist()

# Escolhe um post aleatório dessa lista
texto_escolhido = random.choice(banco_de_posts)

# Digita o texto
campo_texto.send_keys(texto_escolhido)
time.sleep(2)

# --- Publicar ---
botao_publicar = navegador.find_element(By.XPATH, "//button[normalize-space()='Publicar']")
botao_publicar.click()

# --- Finalização ---
time.sleep(5)
navegador.quit()