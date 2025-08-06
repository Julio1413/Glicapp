
x = []
o = []
xo = int(input('Quem deverá começar? 1 para X e 2 para O: '))
j1 = '    '
j2 = '    '
j3 = '    '
j4 = '    '
j5 = '    '
j6 = '    '
j7 = '    '
j8 = '    '
j9 = '    '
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

# Verifica se X venceu
def verx(x):
    for combinacao in combinacoes_vitoria:
        if all(pos in x for pos in combinacao):
            print('X Venceu!')
            return 1
    else: return 0

# Verifica se O venceu
def vero(o):
    for combinacao in combinacoes_vitoria:
        if all(pos in o for pos in combinacao):
            print('O Venceu!')
            return 1
    else: return 0
def velha():
    print(f'==================')
    print(f'{j1} | {j2} | {j3}')
    print(f'-----|------|-----')
    print(f'{j4} | {j5} | {j6}')
    print(f'-----|------|-----')
    print(f'{j7} | {j8} | {j9}')
    print(f'==================')
while True:
    
    if xo ==1:
        xx = '  X '
        velha()
        c = int(input('Digite a casa onde você, X, irá jogar (1-9): '))
        if c == 1:
            j1 = xx
        elif c == 2:
            j2 = xx
        elif c == 3:
            j3 = xx
        elif c == 4:
            j4 = xx
        elif c == 5:
            j5 = xx
        elif c == 6:
            j6 = xx
        elif c == 7:
            j7 = xx
        elif c == 8:
            j8 = xx
        elif c == 9:
            j9 = xx
        p = 1
        x.append(c)
        print(x)
        xo = 2
        
        print(f'==================')
        if verx(x) == 1:
            print(f'Parabéns, X! Você venceu!')
            velha()
            break
        
    elif xo ==2:
        xx = '  O '
        velha()
        c = int(input('Digite a casa onde você, O, irá jogar (1-9): '))
        if c == 1:
            j1 = xx
        elif c == 2:
            j2 = xx
        elif c == 3:
            j3 = xx
        elif c == 4:
            j4 = xx
        elif c == 5:
            j5 = xx
        elif c == 6:
            j6 = xx
        elif c == 7:
            j7 = xx
        elif c == 8:
            j8 = xx
        elif c == 9:
            j9 = xx
        p = 2
        o.append(c)
        print(o)
        xo = 1
        print(f'==================')
        if verx(o) == 1:
            print(f'Parabéns, O! Você venceu!')
            velha()
            break
