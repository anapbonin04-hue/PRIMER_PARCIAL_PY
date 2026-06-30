from super_heroes_data import superheroes
from list_ import List
from queue_ import Queue 


class Superhero():

    def __init__(self, name, alias, real_name, short_bio, first_appearance, is_villain):

        self.name = name
        self.alias = alias
        self.real_name = real_name
        self.short_bio = short_bio
        self.first_appearance = first_appearance
        self.is_villain = is_villain

    def __str__(self):
        return (f"{self.name} | "
                f"{self.real_name} | "
                f"{self.first_appearance}")


def by_name(item):
    return item.name

def by_real_name(item):
    if item.real_name is None:
        return ""
    return item.real_name

def by_year(item):
    return item.first_appearance


# LISTA 
heroes = List()

heroes.add_criterion("name", by_name)
heroes.add_criterion("real_name", by_real_name)
heroes.add_criterion("year", by_year)


#  CARGA 

for hero in superheroes:

    heroes.append(
        Superhero(
            hero["name"],
            hero["alias"],
            hero["real_name"],
            hero["short_bio"],
            hero["first_appearance"],
            hero["is_villain"]
        )
    )



# A) 
print("\nListado ordenado de los nombres.")

heroes.sort_by_criterion("name")
heroes.show()



# B) 

print("\n Posiciones de The Thing y Rocket Raccoon. ")

pos = heroes.search("The Thing", "name")

if pos is not None:
    print("The Thing esta en la posicion:", pos)

pos = heroes.search("Rocket Raccoon", "name")

if pos is not None:
    print("Rocket Raccoon esta en la posicion:", pos)


# C) 

print("\nListado de los villanos que se encuentran en la lista.")

for hero in heroes:

    if hero.is_villain:

        print(hero)



# D)

print("\nVillanos que aparecieron antes de 1980.")

cola_villanos = Queue()

for hero in heroes:

    if hero.is_villain:

        cola_villanos.arrive(hero)


cola_aux = Queue()

while cola_villanos.size() > 0:

    villan = cola_villanos.attention()

    if villan.first_appearance < 1980:

        print(villan)

    cola_aux.arrive(villan)


while cola_aux.size() > 0:

    cola_villanos.arrive(cola_aux.attention())


# E) 


print("\nSuperheores que comienzan con  Bl, G, My, y W.")

for hero in heroes:

    if hero.name.startswith(("Bl", "G", "My", "W")):

        print(hero)


# F) 
print("\nPersonajes ordenado por nombre real de manera ascendente.")

heroes.sort_by_criterion("real_name")
heroes.show()



# G) 
print("\nSuperheroes ordenados por fecha de aparación.")

heroes.sort_by_criterion("year")

for hero in heroes:

    if not hero.is_villain:

        print(hero)


# H)

print("\nModificar a el nombre real de .")

pos = heroes.search("Ant-Man", "name")

if pos is not None:

    heroes[pos].real_name = "Scott Lang"

    print(heroes[pos])


# I)

print("\nBiografia incluyen la palabra time-traveling o suit.")

for hero in heroes:

    bio = hero.short_bio.lower()

    if "time-traveling" in bio or "suit" in bio:

        print(hero)

# J) 

print("\nEliminar a Electro y Baron Zemo de la lista y mostrar su información si estan.")

elim = heroes.delete_value("Electro", "name")

if elim is not None:

    print("Electro eliminado")
    print("Nombre:", elim.name)
    print("Alias:", elim.alias)
    print("Nombre real:", elim.real_name)
    print("Biografia:", elim.short_bio)
    print("Primera aparicion:", elim.first_appearance)
    print("Villano:", elim.is_villain)

else:
    print("Electro no se encuentra en la lista")


elim = heroes.delete_value("Baron Zemo", "name")

if elim is not None:

    print("\nBaron Zemo eliminado")
    print("Nombre:", elim.name)
    print("Alias:", elim.alias)
    print("Nombre real:", elim.real_name)
    print("Biografia:", elim.short_bio)
    print("Primera aparicion:", elim.first_appearance)
    print("Villano:", elim.is_villain)

else:
    print("Baron Zemo no se encuentra en la lista")