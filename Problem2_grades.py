Students = [
    ("Aly", 12),
    ("Fatou", 17),
    ("Moussa", 9),
    ("Awa", 14),
    ("Ibrahima", 7),
]
def calculer_moyenne(students):
    total = 0
    for student in students:
        total += student[1]
    return total / len(students)
def obtenir_admis(students):
    admis = []
    for student in students:
        if student[1] >= 10:
            admis.append(student)
    return admis

# Affiche tous les etudiants avec leurs notes
print("Liste des etudiants et leurs notes:")
for student in Students:
    print(f"{student[0]}: {student[1]}")

# Calcule et affiche la moyenne de la classe
moyenne = calculer_moyenne(Students)
print(f"Moyenne de la classe: {moyenne}")

# Calcule et affiche la note maximale et minimale
notes = [student[1] for student in Students]
note_maximale = max(notes)
note_minimale = min(notes)
print(f"Note maximale: {note_maximale}")
print(f"Note minimale: {note_minimale}")

# Affiche la liste des etudiants admis et des etudiants ajournee
admis = obtenir_admis(Students)
ajournee = [student for student in Students if student not in admis]
print("Etudiants admis:")
for student in admis:
    print(f"{student[0]}: {student[1]}")
print("Etudiants ajournee:")
for student in ajournee:
    print(f"{student[0]}: {student[1]}") 
    
# Cree une nouvelle liste contenant les noms des etudiants admis, triee par ordre alphabetique
noms_admis = [student[0] for student in admis]  
noms_admis.sort()
print("Noms des etudiants admis (triee par ordre alphabetique):")
for nom in noms_admis:
    print(nom)
    
