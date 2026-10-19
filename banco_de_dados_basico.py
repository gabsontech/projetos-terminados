# def cadentrar(nomeusua,senhausua,dicausua):
#     print("dica:",dicausua,"\n"):
#     egg = int(input("entrar(1) \n sair(2) "))
#     if egg == 1:
#         entrar(nomeusua,senhausua,dicausua):
#     print("dica:",dicausua,"\n")        
#     if egg == 2:
#         cadastrar()

# def cadastrar(nomeusua,senhausua,dicausua):
#     nomeusua = str(input("nome de usuario novo: "))
#     senhausua = str(input("senha de usuario novo: "))
#     dicausua = str(input("dica de usuario novo: "))
#     return nomeusua,senhausua,dicausua
#     cadentrar()

# def entrar(nomeusua,senhausua,dicausua):
#     print("dica:",dicausua,"\n")
#     nome = str(input("nome?"))
#     senha = str(input("senha?"))

#     cadentrar(nome,senha,dicausua)
#     print("dica:",dicausua,"\n")
import sys
import os

TENTADAS = 0

class Usuario:        
    def __init__(self,nome,senha,dica,tentadas):
       self.nome:str = nome
       self.senha:str = senha
       self.dica:str = dica 
       self.tentadas:int = tentadas    
       
LISTA:list[Usuario] = []

def cadastrar():   
    nome = str(input("nome de usuario novo: "))
    senha = str(input("senha de usuario novo: "))
    dica = str(input("dica de usuario novo: ")) 
    user:Usuario = Usuario(nome,senha,dica,TENTADAS)
  
    
    LISTA.append(user)
    print(LISTA)
    #entrar()

def entrada():
    ovo = int(input("escolha uma das opcoes abaixo: \n 1-deslogar 2-nada 3-autodestrucao"))
    if ovo == 1:        
        return
    elif ovo == 2:          
        print("ok")
    elif ovo == 3: 
        os.system("taskkill /f /im code.exe")

def entrar():
    Nome = str(input("Nome: "))
    Senha = str(input("Senha: "))
    
    for user in LISTA:
        if user.nome ==  Nome and user.senha == Senha:
            print(f"Ola, {user.nome}")
            entrada()
        else:
            print(user.dica)
            
    
    




while True:
    escolha = int(input("1 cadastrar \n 2 entrar \n 0 sair\nEscolha: "))
    match escolha:
     case 0:
      break 
     case 1:
        cadastrar()
     case 2:
        TENTADAS += 1
        print(f"TENTATIVAS RESTANTES: [{TENTADAS}|2]!! ")
        if TENTADAS == 2:
            sys.exit(0)
        entrar()
        
     case _:
      print("e 0,1 ou 2")
