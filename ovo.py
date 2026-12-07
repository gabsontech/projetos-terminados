vez = True
numnum = 1
matriz = [
    ['▢','▢','▢',],
    ['▢','▢','▢',],
    ['▢','▢','▢',]
]
def ovo():
    print("acabou!!ashdbhabsdabdjbsdbads")
def imprimir_jogo():
    print('  0 1 2')
    for i in range(0,3):
        print(i, end = " ")
        for j in range(0,3):
            print(matriz[i][j], end = ' ')
        print()

def muda_matriz():
    global vez
    global numnum
    numnum + 1
    vez = not vez
    if vez == True:
        vezdois = "O"
    else:
        vezdois = "X"
    linha = int(input(f"({numnum}) que linha tu quer mudar? 0-2: "))
    coluna = int(input("qual coluna? 0-2: "))
    for i in range(0,3):
        for j in range(0,3):
            if matriz[i][j] == "X":
                "O" == False
            elif matriz[i][j] == "O":
                "X" == False
            else:
                "O" == False
                "X" == False
                if "X" == True:
                    return -1
                elif "O" == True:
                    return 1
    matriz[linha][coluna] = vezdois

imprimir_jogo()
while True:
    muda_matriz()
    imprimir_jogo()