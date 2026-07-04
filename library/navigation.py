import os, menu, translation

def showDasboard():
    pass

def showPeopleManagement():
    menu.showMenu(
        [
            f"Cadastrar {translation.traducao["PERSON"]}", f"Editar {translation.traducao["PERSON"]}",
            f"Listar {translation.traducao["PEOPLE"]}"
        ])

# As router
def dispatch(nav: int, desc: str):
    os.system("cls")
    print("="*45)
    match(nav):
        # Dashboard
        case 1:
            print(desc)
            showDasboard()
            
        # Gerenciamento people
        case 2:
            print(desc)
            showPeopleManagement()
    print("="*45)
            
    
    