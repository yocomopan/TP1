"""
Ivan Zheryakov 402
2025-09-09

"""
age = 9
nom = "Ivan"
print(nom + " " + str(age))

protocol = "https://"
site = "starpage"
extension = "com"
url = "{}www.{}.{}".format(protocol, site, extension)
print(url)

site = "google"
url = f"{protocol}www.{site}.{extension}"
print(url)
"""
name = input("what is your name? ")
print(f"Hello {name}")
type(name)
print(type(name))
"""

def salutation_et_hello(nom):
    print(f"Hello {nom}")

# Sorta like a repeat but prints what's written in salutation_et_hello()
salutation_et_hello("World!")
nom_usager = "DlroW!"
salutation_et_hello(nom_usager)


def salutation_et_bonjour(nom):
    print(f"Bonjour {nom}")
    return f"Hello {nom}"
salutation = salutation_et_bonjour("Luc")
print(salutation)
print(salutation_et_bonjour("Luc"))



