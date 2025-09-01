# Variaveis

opcao_cabelo = ["preto", "loiro", "castanho"]
opcao_tipo_cabelo = ["liso", "cacheado", "crespo"]
opcao_cor_olhos = ["preto", "castanho", "azul", "verde"]
opcao_altura = ["baixo", "médio", "alto"]

def coletar_dados():
   
   #validação da cor do cabelo
    while True:
      opcao_cabelo = input("Digite a cor do seu cabelo natural (preto, loiro, castanho): ").strip().lower()
      if opcao_cabelo in["preto", "loiro", "castanho"]:
         break
      else:
            print("Opção inválida. Tente novamente.")

    #validação do tipo do cabelo
    while True:
       opcao_tipo_cabelo = input("Digite o tipo do seu cabelo (Liso, Cacheado, Crespo): ").strip().lower()
       if opcao_tipo_cabelo in ["liso", "cacheado", "crespo"]:
          break
       else:
           print("Opção inválida. Tente novamente.")
    
    #validação da cor dos olhos
    while True:
       opcao_cor_olhos = input("Digite a cor dos seus olhos (preto, castanho, azul ou verde): ").strip().lower()
       if opcao_cor_olhos in ["preto", "castanho", "azul", "verde"]:
          break
       else:
           print("Opção inválida. Tente novamente.")

    #validação da altura
    while True:
       opcao_altura = input("Digite a sua altura (baixo, médio, alto): ").strip().lower()
       if opcao_altura in ["baixo", "médio", "alto"]:
          break
       else:
           print("Opção inválida. Tente novamente.")

    return opcao_cabelo, opcao_tipo_cabelo, opcao_cor_olhos, opcao_altura

opcao_cabelo, opcao_tipo_cabelo, opcao_cor_olhos, opcao_altura = coletar_dados()

import csv

#Lê o arquivo CSV e carrega os dados em um dicionário
def carregar_mapa_regioes (mapa_regioes):
    # O dicionário deve ser criado aqui, vazio
    regioes = {}

     # Abre o arquivo CSV para leitura
    with open (mapa_regioes, mode = 'r', encoding = 'utf-8') as arquivo_csv:
        Leitor_csv = csv.reader(arquivo_csv)
        next(Leitor_csv) # Pula o cabeçalho
        
        for linha in Leitor_csv:
            if len(linha) == 5:
                #cria uma tupla chave com as primeiras 4 caracteristicas
                chave = tuple(linha[:4])
                 # A 5ª coluna é o valor (a categoria) 0, 1, 2, 3
                valor = linha[4]
                regioes [chave] = valor
    return regioes      

# Carregar o dicionário com os dados do arquivo CSV

mapa_regioes = carregar_mapa_regioes('mapa_regioes.csv')

# Coletar os dados inseridos pelo usuário

#opcao_cabelo, opcao_tipo_cabelo, opcao_cor_olhos, opcao_altura = coletar_dados()

# Criar a tupla para a busca no dicionário

caracteristicas_busca = (opcao_cabelo, opcao_tipo_cabelo, opcao_cor_olhos, opcao_altura)

# Encontrar a região correspondente no dicionário

regiao_encontrada = mapa_regioes.get(caracteristicas_busca, 'Região não encontrada')

# Exibir o resultado

print(f"\nA regiáo correspondente às características fornecidas é: {regiao_encontrada}")