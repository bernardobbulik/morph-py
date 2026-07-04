'''
ROAD TO MORPH MVP
'''

from library import menu, navigation, translation

menuOptions = ["Visualizar seu negócio", f"Gerenciar {translation.traducao["PEOPLE"]}", "SERVICE"]

while True:
    menu.showMenu(menuOptions)
    # MAIN
    try:
        nav = int(input("Navegue: "))
        if(nav in range(1, len(menuOptions)+1)):
            navigation.dispatch(nav, menuOptions[nav].upper())
        elif(nav == len(menuOptions)+1):
            print("Bye, bye...")
            exit(0)
        else:
            pass
    except ValueError:
        print("Digite um valor válido!")
    except Exception:
        print("Um erro inesperado aconteceu!")
        break
    