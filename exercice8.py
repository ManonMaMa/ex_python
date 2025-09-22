heure_str = input("quelle heure est-il au format hh:mm :")
inputUserList = heure_str.split(":")
heures = int(inputUserList[0])
minutes = int(inputUserList[1]) + 1
while minutes >= 60 : 
    minutes = minutes - 60
    heures += 1
while heures >= 24 :
    heures = heures - 24
print ("Dans une minute il sera ", heures, " heures ", minutes)
