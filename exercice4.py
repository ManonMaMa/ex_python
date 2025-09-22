age_str = input("donne moi ton age, je t'infromerais de ta categorie :")
age = int(age_str)
if age <= 7:
    print("Tu es Poussin")
elif age <= 9:
    print("Tu es Pupille")
elif age <= 11:
    print("Tu es Minime")
else:
    print("Tu es Cadet")