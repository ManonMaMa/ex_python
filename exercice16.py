liste_nombre = []
nb_str = input("Entrer le premier nombre : ")
nb = int(nb_str)
liste_nombre.append(nb)
for i in range(19):
    nb_nombre = i + 2
    nb_str = input("Entrer le" + str(nb_nombre) + "ème nombre : ")
    nb = int(nb_str)
    liste_nombre.append(nb)

nb_max = liste_nombre[0]
for i in range(19):
    if nb_max < liste_nombre[i+1]:
        nb_max = liste_nombre[i+1]

print("Le plus grand de ces nombres est : ", nb_max)