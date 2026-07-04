traducao = dict()
customerType = "PETSHOP"

'''
Traduções
'''

match(customerType.upper()):
    case "PETSHOP":
        people = "pets"
        person = "pet"
        service = "LIMPEZA DE PET"

traducao = {
    "PEOPLE": people,
    "SERVICE": service,
    "PERSON": person,
}