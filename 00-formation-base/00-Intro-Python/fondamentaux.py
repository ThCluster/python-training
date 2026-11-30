#!/usr/bin/env python3
# Auteur : [Votre nom]
# Date : 2025-01-XX
# Description : Script d'apprentissage des fondamentaux Python

# Bienvenue dans l'apprentissage des fondamentaux Python
print("=== Fondamentaux de Python ===")

print("\n1. Variables et types de données")

# Déclaration de variables de différents types
nom = "Alice"  # Chaîne de caractères (str)
age = 30       # Entier (int)
taille = 1.75  # Flottant (float)
est_majeur = True  # Booléen (bool)

# Affichage des variables avec leur type
print(f"Nom: {nom} (type: {type(nom).__name__})")
print(f"Age: {age} (type: {type(age).__name__})")
print(f"Taille: {taille} (type: {type(taille).__name__})")
print(f"Est majeur: {est_majeur} (type: {type(est_majeur).__name__})")

### Etape 4. Pratiquer les opérations mathématiques
# === OPÉRATIONS MATHÉMATIQUES ===
print("\n2. Opérations mathématiques")

a = 10
b = 3

# Les opérations de base
addition = a + b
soustraction = a - b
multiplication = a * b
division = a / b
modulo = a % b

print(f"a = {a}, b = {b}")
print(f"Addition: {a} + {b} = {addition}")
print(f"Soustraction: {a} - {b} = {soustraction}")
print(f"Multiplication: {a} * {b} = {multiplication}")
print(f"Division: {a} / {b} = {division:.2f}")
print(f"Modulo: {a} % {b} = {modulo}")

# Priorités des opérations
resultat1 = 5 + 2 * 3
resultat2 = (5 + 2) * 3
print(f"\nPriorités: 5 + 2 * 3 = {resultat1}")
print(f"Avec parenthèses: (5 + 2) * 3 = {resultat2}")

# === MANIPULATION DE CHAÎNES ===
print("\n3. Manipulation de chaînes de caractères")

chaine1 = "Bonjour"
chaine2 = "Python"

# Opérations sur les chaînes
concatenation = chaine1 + ", " + chaine2
longueur = len(chaine1)
premier_caractere = chaine1[0]
sous_chaine = chaine2[0:3]

print(f"Chaîne 1: '{chaine1}'")
print(f"Chaîne 2: '{chaine2}'")
print(f"Concaténation: '{concatenation}'")
print(f"Longueur de '{chaine1}': {longueur}")
print(f"Premier caractère de '{chaine1}': '{premier_caractere}'")
print(f"Sous-chaîne '{chaine2}'[0:3]: '{sous_chaine}'")






# === CONVERSIONS DE TYPES ===
print("\n5. Conversions entre types")

# Conversion de chaîne vers nombre
nombre_texte = "123"
nombre_entier = int(nombre_texte)
nombre_flottant = float(nombre_texte)

# Conversion booléenne
print(f"bool(1): {bool(1)}")
print(f"bool(0): {bool(0)}")
print(f"bool(''): {bool('')}")
print(f"bool('Hello'): {bool('Hello')}")
