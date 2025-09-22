nb_str = input("donne moi un nombre, je te dirais ensuite si il est positif ou negatif :")
nb = int(nb_str)
if nb < 0:
    print("Ce nombre est strictement negatif")
if nb >= 0:
    print("Ce nombre est strictement positif")
if nb == 0:
    print("Ce nombre est nul")