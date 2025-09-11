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

chine_1 = "The zen"
chine_2 = " of Python"
chine_3 = chine_1 + chine_2
print(chine_3)
print(len(chine_3))
print("number of caractères : " + str(len(chine_1)))
print(f"number of caractères : {len(chine_1)}")

# multiplication of chines
print("-=-=-multiplication of chines-=-=-")

chine_4 = chine_1 * 3
print(chine_4)
print(str(len(chine_1)) + "  " + str(len(chine_4)))  # len() = number of characters present

# Looped for and while
print("-=-=-Looped for and while-=-=-")
chine = "The zen of Python"
i = 0
while i < len(chine):
    print(chine[i])
    i = i + 1

for car in chine:
    print(car, end="")
print("")

print('-=-=-Low/Up and count find replace-=-=-')
print(chine.lower())
print(chine.upper())
print(chine.count("th"))
print(chine.find("th"))  # position 13
print(chine.replace("Python", "C++"))

chine = "a = 8"
for car in chine:
    if car.isalnum():
        print(car + " is alnum")
    if car.isalpha():
        print(car + " is alpha")
    if car.isdigit():
        print(car + " is digit")
    if car.isspace():
        print(car + " is space")

print("-=-=-starts with strip and ends with split-=-=-")
chine = "The zen of Python  "
print(chine.startswith("T"))
print(chine.endswith("Python"))
print(chine.strip())
print(chine.split(" "))
print(len(chine.split(" ")))

