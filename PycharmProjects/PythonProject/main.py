# a=5 # python alege tipul variabilei din context
# a=input() # returneaza string, nu putem concatena cu int
# print(a+5)
# => type()

# / vs. //, * vs. **
# string => imutabile # slicing
# a="python"
# print(a[0]) - primul caracter
# print(a[0:2:1]) - NU primele 3 caractere
# # [start:stop:step], stop exclusiv (il consideram ca stop-1)
# print(a[0:3:1]) - primele 3 caractere
# print(a[::1]) - toate caracterele
# print(a[:4:1]) - primele 4 caractere
# print(a[::-1]) - de la coada la cap

# user = input("user: ")
# password = input("parola: ")
# print('*' * len(password))

# print('ana are mere'.upper())

# l1 = [1, 3.14, 'a', True] # pot avea orice tip de date intr-o lista, mutabila; slicing
# print(l1[::-1])
# # => list()
# print(l1)
#
# l2 = [241, 11, 5, 78, 92, 0, -3]
# print(sorted(l2))
# print(l2)
# print(l2.sort())
# l2.sort()
# print(l2)

# a = l1[0]
# b = l1[1]
# # a, b = l1 # nu stie ce sa faca cu restul valorilor =>
# a, b, *rest = l1
# print(a)

# matrice = lista de liste
# m1 = [[1, 2],
#       [3, 4],
#       [4, 5]]
# print(m1)
# # tuplul - imutabil, lista - mutabila
# tuplu = (1, 2, 3, 4)
# print(tuplu)
# lista = list(tuplu)
# print(lista)
# lista2 = [4, 5, 6]
# print(lista2)
# tuplu2 = tuple(lista2)
# print(tuplu2)

# set - colectie neordonata, list - colectie ordonata
# s1 = {1, 7, 2}
# print(s1)
# print(s1) # ordinea este diferita
# print(s1) # ordinea este diferita
# s2 = {1, 7, 7, 2} # nu accepta duplicate
# print(s2)
# s3 = {1, 3, 9, 2}
# print(s3)
# print(s3.intersection(s2))

# l = [1, 2, 3, 7, 7]
# print(l)
# s1 = set(l)
# print(s1)
# l2 = list (s1)
# print(l2)
# s2 = set(l2) # pierdem ordinea elementelor
# print(s2)

# a = [1, 3, 2]
# a.sort()
# print(a) # a este modificat
#
# a = [1, 3, 2]
# sorted(a)
# print(a) # a ramane nealterat, trebuie sa salvez valoarea sortata intr-o alta variabila

# dictionary (colectie de perechi cheie-valoare)
# d1 = {'nume' : 'Ana',
#       'varsta' : 11,
#       'nota' : 5,
#       1:5}
# print(d1)
