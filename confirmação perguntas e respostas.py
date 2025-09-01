#while True:
print ("Responda com o que mais você se indentifica.")
print ("Qual a cor do seu cabelo natural?")
print ("Preto, Loiro, Ruivo?")
cabelo = input ()
print ("Qual o tipo do seu cabelo?")
print ("Liso, cacheado, crespo?")
tipo_cabelo = input ()
print ("Qual a cor dos seus olhos?")
print ("Azul ou verdes, castanho, preto?")
cor_olhos = input ()
print ("Qual sua altura aproximada?")
print ("Baixa, media, alta?")
print ("Em metros:\nBaixo = 1,60\nMédio = 1,70\nAlto = 1,80?")
altura = input ()

def confirmar (cabelo, tipo_cabelo, cor_olhos, altura):
    print ("Confirme suas respostas:")
    print (f"cabelo: {cabelo}, tipo do cabelo: {tipo_cabelo}, cor dos olhos: {cor_olhos}, altura: {altura}")
    confirmacao = input ("Está correto? (sim/não)")
    if confirmacao.lower() == "sim" or "s":
        print ("Respostas confirmadas.")
    else: confirmacao.lower() == "não" or "n"
    print ("Responda novamente.")  
confirmar(cabelo, tipo_cabelo, cor_olhos, altura)

def respostas (cabelo, tipo_cabelo, cor_olhos, altura):
    if cabelo == "preto" and tipo_cabelo == "liso" and cor_olhos == "preto" and altura == "baixo":
       print ("você pode ser desendente de asiáticos.")
    elif cabelo == "preto" and tipo_cabelo == "liso" and cor_olhos == "preto" and altura == "médio":
       print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "preto" and tipo_cabelo == "liso" and cor_olhos == "preto" and altura == "alto":
       print ("você pode ser desendente de europeus.")
    elif cabelo == "preto" and tipo_cabelo == "liso" and cor_olhos == "castanho" and altura == "baixo":
       print ("você pode ser desendente de africanos.")
    elif cabelo == "preto" and tipo_cabelo == "liso" and cor_olhos == "castanho" and altura == "médio":
       print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "preto" and tipo_cabelo == "liso" and cor_olhos == "castanho" and altura == "alto":
         print ("você pode ser desendente de europeus.")
    elif cabelo == "preto" and tipo_cabelo == "liso" and cor_olhos == "azul ou verdes" and altura == "baixo":
         print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "preto" and tipo_cabelo == "liso" and cor_olhos == "azul ou verdes" and altura == "médio":
         print ("você pode ser desendente de europeus.")
    elif cabelo == "preto" and tipo_cabelo == "liso" and cor_olhos == "azul ou verdes" and altura == "alto":
         print ("você pode ser desendente de europeus.")
    elif cabelo == "preto" and tipo_cabelo == "cacheado" and cor_olhos == "preto" and altura == "baixo":
            print ("você pode ser desendente de africanos.")
    elif cabelo == "preto" and tipo_cabelo == "cacheado" and cor_olhos == "preto" and altura == "médio":
            print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "preto" and tipo_cabelo == "cacheado" and cor_olhos == "preto" and altura == "alto":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "preto" and tipo_cabelo == "cacheado" and cor_olhos == "castanho" and altura == "baixo":
            print ("você pode ser desendente de africanos.")
    elif cabelo == "preto" and tipo_cabelo == "cacheado" and cor_olhos == "castanho" and altura == "médio":
            print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "preto" and tipo_cabelo == "cacheado" and cor_olhos == "castanho" and altura == "alto":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "preto" and tipo_cabelo == "cacheado" and cor_olhos == "azul ou verdes" and altura == "baixo":
            print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "preto" and tipo_cabelo == "cacheado" and cor_olhos == "azul ou verdes" and altura == "médio":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "preto" and tipo_cabelo == "cacheado" and cor_olhos == "azul ou verdes" and altura == "alto":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "preto" and tipo_cabelo == "crespo" and cor_olhos == "preto" and altura == "baixo":
            print ("você pode ser desendente de africanos.")
    elif cabelo == "preto" and tipo_cabelo == "crespo" and cor_olhos == "preto" and altura == "médio":
            print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "preto" and tipo_cabelo == "crespo" and cor_olhos == "preto" and altura == "alto":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "preto" and tipo_cabelo == "crespo" and cor_olhos == "castanho" and altura == "baixo":
            print ("você pode ser desendente de africanos.")
    elif cabelo == "preto" and tipo_cabelo == "crespo" and cor_olhos == "castanho" and altura == "médio":
            print ("você pode ser desendente de uma mistura de etinias.")   
    elif cabelo == "preto" and tipo_cabelo == "crespo" and cor_olhos == "castanho" and altura == "alto":
            print ("você pode ser desendente de europeus.") 
    elif cabelo == "preto" and tipo_cabelo == "crespo" and cor_olhos == "azul ou verdes" and altura == "baixo":
            print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "preto" and tipo_cabelo == "crespo" and cor_olhos == "azul ou verdes" and altura == "médio":
            print ("você pode ser desendente de europeus.") 
    elif cabelo == "preto" and tipo_cabelo == "crespo" and cor_olhos == "azul ou verdes" and altura == "alto":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "loiro" and tipo_cabelo == "liso" and cor_olhos == "preto" and altura == "baixo":    
            print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "loiro" and tipo_cabelo == "liso" and cor_olhos == "preto" and altura == "médio":    
            print ("você pode ser desendente de europeus.")
    elif cabelo == "loiro" and tipo_cabelo == "liso" and cor_olhos == "preto" and altura == "alto":    
            print ("você pode ser desendente de europeus.")   
    elif cabelo == "loiro" and tipo_cabelo == "liso" and cor_olhos == "castanho" and altura == "baixo":    
            print ("você pode ser desendente de uma mistura de etinias.")
    elif cabelo == "loiro" and tipo_cabelo == "liso" and cor_olhos == "castanho" and altura == "médio":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "loiro" and tipo_cabelo == "liso" and cor_olhos == "castanho" and altura == "alto":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "loiro" and tipo_cabelo == "liso" and cor_olhos == "azul ou verdes" and altura == "baixo":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "loiro" and tipo_cabelo == "liso" and cor_olhos == "azul ou verdes" and altura == "médio":
            print ("você pode ser desendente de europeus.")
    elif cabelo == "loiro" and tipo_cabelo == "liso" and cor_olhos == "azul ou verdes" and altura == "alto":
            print ("você pode ser desendente de europeus.") 
    elif cabelo == "loiro" and tipo_cabelo == "cacheado" and cor_olhos == "preto" and altura == "baixo":    
            print ("você pode ser desendente de uma mistura de etinias.") 
    