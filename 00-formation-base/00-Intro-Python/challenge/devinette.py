nombre_mystere = 33
essais = 0                      # Critère 5 : compteur d'essais (accumulateur)
trouve = False                  # Critère 2 : booléen qui contrôle la boucle

while not trouve:               # Critère 2 : boucle while avec booléen
    saisie = input("Devine le nombre mystère (entre 1 et 100) : ")  # Critère 4 : message clair
    try:                        # Critère 6 (bonus) : gérer les lettres
        choix = int(saisie)     # Critère 3 : conversion en entier
    except ValueError:
        print("Entrée invalide : tape un nombre entier.")  # Critère 4 : message clair
        continue                # Critère 1 : pas de plantage, on recommence

    if choix < 1 or choix > 100:
        print("Le nombre doit être entre 1 et 100.")       # Critère 4
        continue

    essais = essais + 1         # Critère 5 : un essai valide de plus

    if choix > nombre_mystere:  # Critère 3 : comparaison d'entiers
        print("C'est plus petit.")    # Critère 4
    elif choix < nombre_mystere:
        print("C'est plus grand.")    # Critère 4
    else:
        trouve = True           # Critère 2 : la condition devient fausse, la boucle s'arrête

print("Bravo ! Tu as trouvé en", essais, "essais")  # Critère 5 : affiché une seule fois à la fin