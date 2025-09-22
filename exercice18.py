def nombre_voyelles(word):
    nb_voyelles = 0
    word = word.lower()
    for letter in word:
        if letter in ['a', 'e', 'i', 'o', 'u', 'y']:
            nb_voyelles += 1

    return nb_voyelles

word = input("Entrer un mot : ")
nb_voyelles_tot = nombre_voyelles(word)
print("Il y a", nb_voyelles_tot, "voyelles dans le mot", word)