import turtle
import random
def dessiner_carre(taille, couleur):
    turtle.fillcolor(couleur)
    turtle.begin_fill()
    for _ in range(4):
        turtle.forward(taille)
        turtle.right(90)
    turtle.end_fill()
def dessiner_triangle(taille, couleur):
    turtle.fillcolor(couleur)
    turtle.begin_fill()
    for _ in range(3):
        turtle.forward(taille)
        turtle.right(120)
    turtle.end_fill()
def dessiner_cercle(taille, couleur):
    turtle.fillcolor(couleur)
    turtle.begin_fill()
    turtle.circle(taille)
    turtle.end_fill()

# Demander a l'utilisateur un nombre entier N
N = int(input("Entrez un nombre entier N (entre 0 et 9): "))

# Liste des couleurs possibles
couleurs = ["red", "blue", "green", "yellow", "purple", "orange", "pink", "cyan"]    

# Dessiner N formes geometriques aleatoires
for _ in range(N):
    forme = random.choice(["carre", "triangle", "cercle"])
    taille = random.randint(20, 200)
    couleur = random.choice(couleurs)
    x = random.randint(-200, 200)
    y = random.randint(-200, 200)
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()
    if forme == "carre":
        dessiner_carre(taille, couleur)
    elif forme == "triangle":
        dessiner_triangle(taille, couleur)
    elif forme == "cercle":
        dessiner_cercle(taille, couleur)
turtle.done()
