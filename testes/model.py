ganhou = False
x = []
o = []
vez ='  X  '
j1 = '     '
j2 = '     '
j3 = '     '
j4 = '     '
j5 = '     '
j6 = '     '
j7 = '     '
j8 = '     '
j9 = '     '
print('---------------Jogo-da-velha---------------')
combinacoes_vitoria = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
    [1, 4, 7],
    [2, 5, 8],
    [3, 6, 9],
    [1, 5, 9],
    [3, 5, 7]
]
def velha():
    print('===============')
    print(f'{j1}|{j2}|{j3}')
    print(f'-----+-----+-----')
    print(f'{j4}|{j5}|{j6}')
    print(f'-----+-----+-----')
    print(f'{j7}|{j8}|{j9}')
while ganhou==False:
    def venceu():
        global ganhou
        for a,b,c in combinacoes_vitoria:
            if a in x and b in x and c in x:
                print('X venceu!')
                ganhou = True
            elif a in o and b in o and c in o:
                print('O venceu!')
                ganhou = True
        if len(x) + len(o) == 9 and not ganhou:
            print('Velha!')
            ganhou = True
        velha()
           
    velha()
    jogada = int(input(f'{vez}, escolha uma casa:\n(1-9) '))
    if jogada < 1 or jogada > 9:
        print('Jogada inválida! Escolha um número entre 1 e 9.')
    else:
        if jogada in x or jogada in o:
            print('Casa já ocupada! Escolha outra casa.')
        else:
            if vez == '  X  ':
                x.append(jogada)
                if jogada == 1:
                    j1 = '  X  '
                elif jogada == 2:
                    j2 = '  X  '
                elif jogada == 3:
                    j3 = '  X  '
                elif jogada == 4:
                    j4 = '  X  '
                elif jogada == 5:
                    j5 = '  X  '
                elif jogada == 6:
                    j6 = '  X  '
                elif jogada == 7:
                    j7 = '  X  '
                elif jogada == 8:
                    j8 = '  X  '
                elif jogada == 9:
                    j9 = '  X  '
                vez = '  O  '
            else:
                o.append(jogada)
                if jogada == 1:
                    j1 = '  O  '
                elif jogada == 2:
                    j2 = '  O  '
                elif jogada == 3:
                    j3 = '  O  '
                elif jogada == 4:
                    j4 = '  O  '
                elif jogada == 5:
                    j5 = '  O  '
                elif jogada == 6:
                    j6 = '  O  '
                elif jogada == 7:
                    j7 = '  O  '
                elif jogada == 8:
                    j8 = '  O  '
                elif jogada == 9:
                    j9 = '  O  '
                vez = '  X  '
            venceu()