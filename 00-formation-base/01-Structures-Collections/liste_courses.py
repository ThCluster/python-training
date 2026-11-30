ma_liste = [50, 30 ,20 ,40, 10]
# print(ma_liste)
# print(ma_liste[0])
# print(ma_liste[1])
# print(ma_liste[2])
# print(ma_liste[3])
# print(ma_liste[4])
sous_liste = ma_liste[0:5:2]
# Ajout
ma_liste.append(60)
ma_liste.append(70)
# Insertion a une positio,
ma_liste.insert(0, 9)
# Ajout de plusieurs valuers []
ma_liste.extend([80,90,100])
# Supprimé un nombre en le ciblant
ma_liste.remove(9)
#Supprimer le dernier de la lsite
ma_liste.pop()
ma_liste[0]= 15
print(ma_liste)
print(len(ma_liste))
#la position
position = ma_liste.index(20)
print(position)
#verification de la présence d'une valeur ou objet
print(20 in ma_liste)
# sort pour ranger en ordre
ma_liste.sort()
# print(ma_liste)
ma_liste = list(range(10))
print(ma_liste)
#les occurences 
ma_list = [10, 20, 20, 30, 20]
print(ma_list.count(20))
