heure_str = input("donne moi une date au format jj:mm:aaaa :")
inputUserList = heure_str.split(":")
jour = int(inputUserList[0])
mois = int(inputUserList[1])
annee = int(inputUserList[2])

jour_max = 31

if 0 < mois <= 12 and 0 < jour <= 31:

    if mois == 2:
        if annee % 400 == 0:
            bissextile = True
        else: 
            if annee % 100 == 0:
                bissextile = False
            else: 
                if annee % 4 == 0:
                    bissextile = True
                else:
                    bissextile = False
        if bissextile == False:
            jour_max = 28
        else:
            jour_max = 29

    if mois == 4 or mois == 6 or mois == 9 or mois == 11:
        jour_max = 30

    if jour <= jour_max:
        print("Cette date est valide")
    else: 
        print("Cette date est invalide")
    
else:
    print ("Cette date ne peut pas exister")
