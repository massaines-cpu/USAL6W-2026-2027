a = int(input('choisis a :'))
b = int(input('choisis b :'))
s = a + b
print(f'resultat {s}')

print(15/2 + 13.5 // 5 <=8)
print( 2**2*5 % 3.5)
print(7+3//2 != 8%2)

print(not(2<1))
print(True and (5!=6))

ch = 'Bython'
print(ch[0], ch[3])
print(ch[-1], ch[-6])
ch2 = ch.replace('B','P', 1)
print(ch2)

ch1= 'programmer'
ch2= 'en'
ch3= 'PYTHON'

ch = ch1 +' '+ ch2 +' '+ ch3
print(ch)
print(ch.count('m'))
print(ch.find(ch3))
print(ch2.isupper())
print(ch3.isupper())

liste = ['rouge', 'bleu', 'vert']
print(liste[-2])
liste[0] = 'orange'
print(liste)

liste = [['francky vincent', 'marion chevalier', 22], ['jean-luc melenchon', 'barbie', 300]]

noms.append('guillaume canet')
print(noms)
noms.remove('marion chevalier')
print(noms)
print(noms.index('jean-luc melenchon'))
noms.pop(noms.index('barbie'))
noms.sort()
print(noms)

matrice = [[5,7,8], [8,10,15], [22,4,0]]

print(matrice[1][2])
matrice[1][2]=6

for i in range(len(matrice)):
    print(matrice[i])

for i in range(len(matrice)):
    for j in range(len(matrice[i])):
        print(matrice[i][j])


tuple_1 = (10, 7.5, 19, 5, 9.5)
print(tuple_1[1])
print(type(tuple_1))

liste = list(tuple_1)
liste[1] = 11.5
print(type(liste))

tuple_1 = tuple(liste)
print(tuple_1)

dictionnaire = {'nom': 'massa', 'prenom': 'inès', 'age': '28'}
dictionnaire['naissance'] = 'Mulhouse'
dictionnaire['numéro'] = '06 17 89 22 09'
del dictionnaire['numéro']
print(dictionnaire)




#exercice 1 :
# i = 0
# while i < 11:
#     print(f'9 x {i} = {9*i}')
#     i += 1



#exercice 2 :
taille = 30
# for i in range(8):
#     taille += 14
# print('taille arbre:', taille)
i = 1
while i <= 8:
    taille += 14
    i+=1
print(taille)


#exercice 3 :


total_bille = 0
i = 1

while True :
    try:
        nombre_etage = int(input('nombre_etage: '))
        if nombre_etage > 0 :
            break
        else:
            print('le nombre est negatif')
    except ValueError:
        print('pas le bon format')
        
while i <= 100:
    nb_bille = i**2
    total_bille += nb_bille
    i += 1
print('nombre total de bille', total_bille)

#exercice 4
fibonacci = []
for i in range(0,70):
    somme = 2*i+2
    fibonacci.append(somme)
print(fibonacci)
