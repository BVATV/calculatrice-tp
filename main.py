from fonctions import additionner, soustraire, multiplier, diviser

def demander_nombre(message):
    while True:
        try:
            return float(input(message))
        except ValueError:
            print("Entrée invalide, saisis un nombre.")

def calculer():
    print("=== Calculatrice ===")
    a = demander_nombre("Premier nombre : ")
    op = input("Opération (+, -, *, /) : ").strip()
    b = demander_nombre("Deuxième nombre : ")

    ops = {"+": additionner, "-": soustraire, "*": multiplier, "/": diviser}
    if op not in ops:
        print("Opération non reconnue.")
        return

    try:
        print("Résultat :", ops[op](a, b))
    except ZeroDivisionError as e:
        print("Erreur :", e)

def main():
    while True:
        calculer()
        if input("Refaire un calcul ? (o/n) : ").strip().lower() != "o":
            break

if __name__ == "__main__":
    main()
