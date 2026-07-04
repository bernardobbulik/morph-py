import os
def showMenu(options: list):
    os.system("cls")
    i = 0
    for op in options:
        i+=1
        print(f'[{i}] - {op.upper()}')
    print(f'[{i+1}] - SAIR')
    
