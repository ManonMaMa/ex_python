def somme_de_nombres(*args):
    somme = 0
    for n in args:
        somme += n
    return somme

print(somme_de_nombres(1, 2, 5, 6, 3))