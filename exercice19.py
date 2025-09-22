def nouveau_mot(word, lettre_a_supprimer):
    word = word.lower()
    word_new = word.replace(lettre_a_supprimer, '')

    return word_new

word = input("Entrer un mot : ")
word_new = nouveau_mot(word, 'o')
print("Voici le nouveau mot : ", word_new)