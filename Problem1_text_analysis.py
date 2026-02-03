def compter_voyelles(phrase):
    voyelles = "aeiouy"
    compteur = 0
    for caractere in phrase:
        if caractere in voyelles:
            compteur += 1
    return compteur
# Demande a l'utilisateur d'entrer une phrase
phrase = input("Veuillez entrer une phrase: ")

# Convertit la phrase en minuscules
phrase_minuscule = phrase.lower()

# Decoupe la phrase en une liste de mots
mots = phrase_minuscule.split()

# Affiche le nombre de mots
nombre_de_mots = len(mots)
print("Nombre de mots:", nombre_de_mots)

# Trouve et affiche le mot le plus long
mot_le_plus_long = max(mots, key=len)
print("Mot le plus long:", mot_le_plus_long)

# Compte et affiche le nombre total de voyelles dans la phrase
nombre_de_voyelles = compter_voyelles(phrase_minuscule)
print("Nombre total de voyelles:", nombre_de_voyelles)

# Construit une nouvelle phrase avec les mots de longueur paire en majuscules et les mots de longueur impaire inchangés
nouvelle_phrase = []
for mot in mots:
    if len(mot) % 2 == 0:
        nouvelle_phrase.append(mot.upper())
    else:
        nouvelle_phrase.append(mot)
phrase_finale = ' '.join(nouvelle_phrase)
print("Nouvelle phrase:", phrase_finale)
