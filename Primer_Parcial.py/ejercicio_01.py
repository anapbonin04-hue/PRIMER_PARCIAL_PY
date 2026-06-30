

superheroes = [
    "Hulk",
    "Black Widow",
    "Iron Man",
    "Storm",
    "Scarlet Witch",
    "Adam Warlock",
    "Angel",
    "Ant Man",
    "Beast",
    "Beta Ray Bill",
    "Black Bolt",
    "Black Panther",
    "Cable",
    "Captain America",
    "Captain Britain"
]


# Punto A 

def buscar_capitan(lista, pos):

   
    if pos == len(lista):
        return False

    if lista[pos] == "Captain America":
        return True

    return buscar_capitan(lista, pos + 1)



# Punto B

def listar_superheroes(lista, pos):

    if pos == len(lista):
        return

    print(lista[pos])

   
    listar_superheroes(lista, pos + 1)


######### Programa Principal #########

print("Lista de los 15 superheroes")
listar_superheroes(superheroes, 0)

print()

if buscar_capitan(superheroes, 0):
    print("Captain America si se encuentra en la lista.")
else:
    print("Captain America no se encuentra en la lista.")