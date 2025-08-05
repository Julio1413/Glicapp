combin1 = [1,2,3]
cobin2 = [4,5,6]
cobin3 = [7,8,9]
cobin4 = [1,4,7]
cobin5 = [2,5,8]
cobin6 = [3,6,9]
cobin7 = [1,5,9]
cobin8 = [3,5,7]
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
while True:
    def verx(x):
        if x == combin1 or x == cobin2 or x == cobin3 or x == cobin4 or x == cobin5 or x == cobin6 or x == cobin7 or x == cobin8:
            print('X Venceu!')
            return 1
        return 0
    def vero(o):
        if o == combin1 or o == cobin2 or o == cobin3 or o == cobin4 or o == cobin5 or o == cobin6 or o == cobin7 or o == cobin8:
            print('O Venceu!')
            return 1
        return 0
    if xo ==1:
        xx = ' X '
        print(f'==================')
        print(f'{j1} | {j2} | {j3}')
        print(f'-----|------|-----')
        print(f'{j4} | {j5} | {j6}')
        print(f'-----|------|-----')
        print(f'{j7} | {j8} | {j9}')
        print(f'==================')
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
            break
        
    elif xo ==2:
        xx = ' O '
        print(f'==================')
        print(f'{j1} | {j2} | {j3}')
        print(f'-----|------|-----')
        print(f'{j4} | {j5} | {j6}')
        print(f'-----|------|-----')
        print(f'{j7} | {j8} | {j9}')
        print(f'==================')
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
        if verx(x) == 1:
            print(f'Parabéns, X! Você venceu!')
            break
