# a = int(input('choisis a :'))
# b = int(input('choisis b :'))
# s = a + b
# print(f'resultat {s}')

# print(15/2 + 13.5 // 5 <=8)
# print( 2**2*5 % 3.5)
# print(7+3//2 != 8%2)

# print(not(2<1))
# print(True and (5!=6))

# ch = 'Bython'
# print(ch[0], ch[3])
# print(ch[-1], ch[-6])
# ch2 = ch.replace('B','P', 1)
# print(ch2)

# ch1= 'programmer'
# ch2= 'en'
# ch3= 'PYTHON'
#
# ch = ch1 +' '+ ch2 +' '+ ch3
# print(ch)
# print(ch.count('m'))
# print(ch.find(ch3))
# print(ch2.isupper())
# print(ch3.isupper())
#
# liste = ['rouge', 'bleu', 'vert']
# print(liste[-2])
# liste[0] = 'orange'
# print(liste)

# liste = [['francky vincent', 'marion chevalier', 22], ['jean-luc melenchon', 'barbie', 300]]

# noms.append('guillaume canet')
# print(noms)
# noms.remove('marion chevalier')
# print(noms)
# print(noms.index('jean-luc melenchon'))
# noms.pop(noms.index('barbie'))
# noms.sort()
# print(noms)

matrice = [[5,7,8], [8,10,15], [22,4,0]]

print(matrice[1][2])
matrice[1][2]=6

for i in range(len(matrice)):
    print(matrice[i])

