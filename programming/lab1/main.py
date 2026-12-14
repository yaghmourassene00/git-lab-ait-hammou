"""
Laboratoire 1 - Programmation
Auteur : Ait Hammou Yaghmourassene
Groupe : ФМ-12-26

Programme de démonstration : calculatrice simple et manipulation de chaînes.
"""

def addition(a, b):
    return a + b

def multiplication(a, b):
    return a * b

def salutation(nom):
    return f"Bonjour, {nom} ! Bienvenue dans le laboratoire Git."

def main():
    print("=== Laboratoire 1 : Programmation ===")
    nom = input("Entrez votre nom : ")
    print(salutation(nom))

    a = float(input("Entrez le premier nombre : "))
    b = float(input("Entrez le deuxième nombre : "))

    print(f"Addition : {a} + {b} = {addition(a, b)}")
    print(f"Multiplication : {a} * {b} = {multiplication(a, b)}")

if __name__ == "__main__":
    main()