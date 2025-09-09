"""
Ivan Zheryakov 402
2025-09-09

"""
# 1 letter at a time
print("1 letter at a time")

chaine = "The zen of Python"
print(chaine[1])  # index > 0 : parcours de gauche à droite
print(chaine[-1])  # index < 0 : parcours de droite à gauche
print(chaine[11])
print(chaine[-7])
print(chaine[-8])

# sentence half completed
print("-=-=-sentence half completed-=-=-")

chaine = "The zen of Python"
print(chaine[9:])  # l’index 9 et les derniers
print(chaine[:9])  # les premiers jusqu’à l’index 9
print(chaine[7:12])
print(chaine[:-3])
print(chaine[-3:])
print(chaine[:])

# T/F of what is in the chaine
print("-=-=-T/F of what is in the chaine-=-=-")

print("a" in chaine)
print("a" not in chaine)
print("ze" in chaine)

# chaine + chaine = combination
print("-=-=-chaine + chaine = combination-=-=-")

chine_1 = "The zen "
chine_2 = " of Python"
chine_3 = chine_1 + chine_2
print(chine_3)
print(len(chine_3))
print("nombre de caractères : " + str(len(chine_1)))
print(f"nombre de caractères : {len(chine_1)}")

# multiplication of chines
print("-=-=-multiplication of chines-=-=-")

chine_4 = chine_1 * 3
print(chine_4)

