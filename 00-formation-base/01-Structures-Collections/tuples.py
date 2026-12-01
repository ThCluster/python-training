mon_tuple = (1, 2, 3, 4)
print(mon_tuple)

# mon_tuple[0] = 22
# print(mon_tuple) #TypeError: 'tuple' object does not support item assignment

tuple_mixte = (1, "Python", 3.14, True)
print(tuple_mixte)

tuple_sans_parentheses = 10, 20, 30
print(tuple_sans_parentheses)


liste_exemple = [1, 2, 3, 4]
tuple_liste = tuple(liste_exemple)
print(tuple_liste)

chaine = "Python"
tuple_a_chaine =tuple(chaine)
print(tuple_a_chaine)


mon_tuple = (10, 20, 30, 40, 50)
print(mon_tuple[1])
print(mon_tuple[0])

mon_tuple_sc = (10, 20, 30, 40, 50)
print(mon_tuple_sc[0:3])
print(mon_tuple[1:4])  # Output : (20, 30, 40)

#Concaténation de tuples

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
tuple_concatenation = tuple1 + tuple2
print(tuple_concatenation)


tupleR = (1, 2, 3) * 3
print(tupleR)
print(3 in tupleR) #verifie si 3 existe la dedans

#Utilisation des fonctions intégrées len(), min() et max()

mn_tuple = (10, 20, 30, 40)
print(len(mn_tuple))
print(min(mn_tuple))
print(max(mn_tuple))

tuple_compte = (1, 2, 3, 2, 4, 2)
print(tuple_compte.count(2))
print(tuple_compte.count(1))
print(tuple_compte.count(4))

print("Trdjkn")

tuple_index = (10, 20, 30, 40)
print(tuple_index.index(10))
print(tuple_index.index(30))
print(tuple_index.index(40))
print(tuple_index.index(20))

# tuple nommé

from collections import namedtuple

Point = namedtuple("Point",["X","Y"])
p = Point(10,20)
print(p)

# Accès aux éléments par nom
print(p.X)
print(p.Y)
# Accès aux éléments par indice
print(p[0])

#Utilisation pratique des namedtuples

# Exemple : Représentation d’une personne

Etudiant = namedtuple("Etudiant", ["nom","prenom","age","matricule"])

etd = Etudiant("Djabia","Kassi Vincent André",25,"13050920V")
print(etd.nom)
print(etd.prenom)
print(etd.age)
print(etd.matricule)
print(f"{etd.nom} {etd.prenom} {etd.age} {etd.matricule}")

#convertir en dictionnaire

etd_dict =  etd._asdict() #oublie pas les paramètres
print(etd_dict)

etd_modif = etd._replace(age = 18)
print(etd_modif)


# Fonction qui retourne plusieurs valeurs
def calculs(a, b):
    somme = a + b
    produit = a * b
    return somme, produit  # Retourne un tuple (somme, produit)

resultat = calculs(5, 3)
print(resultat)  # Output : (8, 15)


def calcul(x,y):
    somme = x + x + y
    produit = x * y
    
    return somme, produit

resultats = calcul(20,10)
print(resultats)

# Identifiants attendus (variables globales)
PSEUDO_ATTENDU = "bolosse"
PASSWORD_ATTENDU = 134

def valider_donnees(pseudo_saisi, password_saisi):
    if pseudo_saisi != PSEUDO_ATTENDU:
        return False, "Entrez le bon pseudo"
    if password_saisi != PASSWORD_ATTENDU:
        return False, "Entrez le bon password"
    return True, "Bienvenue"
    
statut, message = valider_donnees("bolosse", 134)   
print(statut)   # Affiche : False
print(message)  # Affiche : Entrez le bon pseudo
