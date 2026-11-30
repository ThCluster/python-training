nombre_mystere = 33
essais = 0
trouve = False

while not trouve:
    saisie = input("Devine le nombre mystère (entre 1 et 100) : ")
    try : 
        choix = int(saisie)
    except ValueError:
        print("Entrée invalide : tape un nombre entier.") 
        continue
    
    if choix < 1 or choix  > 100:
        print("Le nombre doit être entre 1 et 100.") 
        continue
    
    essais = essais + 1
    
    if  choix > nombre_mystere:
        print("C'est plus petit.") 
    elif choix < nombre_mystere:
        print("C'est plus grand.") 
    else :
        trouve = True

print("Bravo ! Tu as trouvé en", essais, "essais")  


        


