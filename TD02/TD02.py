# Exercice 1

def majorite(prenom,age):
    phrase = f'Bonjour {prenom}'
    if age < 18:
        return phrase + " you\'re underage"
    else:
        return phrase + " tu es vieille"

print(majorite('Inès', 28))

# Exercice 2
from math import pi
#prendre un rayon et calculer son volume
def volumeSphere(r:int):
    formule = (4/3)* pi * r**3
    return formule
print(volumeSphere(6))

# Exercice 3
def airePerimRect(longueur:int, largeur:int)-> tuple[float, float]:
    aire = longueur * largeur
    perimetre = (longueur + largeur) * 2
    return aire, perimetre

print(airePerimRect(10,10))

# Exercice 4 
liste = [2, -3, 9, 7, 1, -9, -3, 8]
#supprimer tous les élèments négatifs de la liste
def supprimElementsNegatifs(lis:list)-> list:
    i=0
    while i < len(lis):
        if lis[i] < 0:
            lis.pop(i)
            i-=1
        i+=1
    return lis

print(supprimElementsNegatifs(liste))

def supprimElementsNegatifs(lis:list)-> list:
   return [n for n in lis if n >= 0]

#Jeu 'Nombre mystère'
from random import *

# # le programme choisi un nombre au hasard entre 0 et 100, le nombre mystère.

# choix_mystere = choice(range(1, 100, 1))

# while not False:
#     # il demande à l'utilisateur de le deviner.
#     # utilisateur choisit un nombre.
#     texte = int(input('devine mon nombre:'))
#     # programme compare le nombre avec le nombre mystère

#     if texte == choix_mystere:
#         print('bravo')
#         break
#     elif texte > choix_mystere:
#         print('c\'est moins')
#     else:
#         print('c\'est plus')


def demander_limites() :
    """ Demande a l' utilisateur mini et maxi , et les renvoie . """
    choix_mini = int(input('choix nombre mini : '))
    choix_max = int(input('choix nombre mini : '))
    return choix_mini, choix_max


def tirer_nombre_mystere(mini:int, maxi:int):
    """ Renvoie un entier aleatoire entre mini et maxi inclus ."""
    nombre_mystere = random.randint(mini,maxi)
    return nombre_mystere


def demander_proposition(mini, maxi):
    """ Demande une proposition valide entre mini et maxi ."""
    proposition = int(input(f'Choisis un nombre entre {mini} et {maxi}: '))
    return proposition


def analyser_proposition(proposition, secret):
    """
    Compare proposition et secret .
    Renvoie :
    -1 si trop petit
    1 si trop grand
    0 si correct
    """
    if proposition < secret:
        print("c'est trop petit")
        return -1
    elif proposition > secret:
        print("c'est trop grand")
        return 1
    else:
        print("bravo !!!!!!!!!!!")
        return 0
 


def jouer_une_partie() :
    """ Gère une partie complète du jeu. """
    mini, maxi = demander_limites()
    secret = tirer_nombre_mystere(mini, maxi)
    proposition = demander_proposition(mini, maxi)
    analyse = analyser_proposition(proposition, secret)

    while analyse != 0:
        proposition = demander_proposition(mini, maxi)
        analyse = analyser_proposition(proposition, secret)



def demander_rejouer() :
    """ Demande au joueur s'il veut rejouer. Renvoie True / False ."""
    demande = int(input("rejouer ? oui/non :"))
    if demande = 'oui':
        return True
    else:
        return False

# Programme principal
    if __name__ == " __main__ ":
    print("=== Bienvenue dans le jeu du Nombre Mystere ===")
    while demande True:
        jouer_une_partie()

demander_limites() 