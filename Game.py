import random

def jouer():
    nombre_secret = random.randint(1, 100)
    tentative_max = 10
    tentative = 0
    trouvé = False

    print("Salutation étranger. Tu as l'honneur d'être choisi par le Maître.")
    print("J'ai choisi un nombre entre 1 et 100. Tu as 10 tentatives pour le deviner.")

    while tentative < tentative_max and not trouvé:
        try:
            nombre_joueur = int(input("Saisi ton nombre étranger : "))
        except ValueError:
            print("Dépêche toi ! Tu nous fais perdre notre temps au Maître et moi !")
            continue  # Redemande un nombre sans compter une tentative

        tentative += 1  # Incrémente le nombre de tentatives

        if nombre_joueur > nombre_secret:
            print("Trop grand étranger ! Recommence !")
        elif nombre_joueur < nombre_secret:
            print("Trop petit étranger ! Recommence !")
        else:
            print(f"Alors le Maître ne s'était pas trompé à ton sujet ! Bravo !")
            trouvé = True

    if not trouvé:
        print("Finalement, tu n'étais pas à la hauteur des attentes du Maître.")

# Boucle pour recommencer le jeu
while True:
    jouer()
    recommencer = input("Veux-tu tenter à nouveau ? (o/n) : ")
    if recommencer.lower() != 'o':
        print("Le Maître te salue. À une prochaine fois !")
        break
