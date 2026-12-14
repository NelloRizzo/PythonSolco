print("Hello, World!")
print("Ciao, Mondo!")
print("Hello, World!")
print("Ciao, Mondo!")


def greetings(nome):
    print(f"Ciao, {nome}!")


nome = "Topolino"
greetings("Archimede")

nome = "Paperino"
greetings("Basettoni")

nome = "Paperone"
greetings("Banda Bassotti")


def multiply(a, b):
    print(f"{a} x {b} = {a * b}")


multiply(3, 2)
multiply(5, 8)
multiply(33, 42)


def area(base, altezza):
    print(f"L'area del triangolo è: {base * altezza / 2}")


t1_base = 10
t1_alt = 20
area(t1_base, t1_alt)  # argomenti passati posizionalmente
area(altezza=t1_alt, base=t1_base)  # argomenti passati nominalmente


def my(a, b, c, d, e):
    print(f"{a} {b} {c} {d} {e}")


my(1, 2, e=3, c=4, d=5)


def copy(testo, volte = 1):
    for n in range(0, volte):
        print(testo)


copy("Ciao", 10)
copy(volte=5, testo="Prova")
copy("Hello")

base = 10
altezza = 5
area_tr = base * altezza / 2

def calcola_area(base, altezza):
    """
    Calcola l'area di un triangolo
    """
    area = base * altezza / 2
    return area

a = calcola_area(10, 4)
print(a)

print(calcola_area(10, 2))
print(calcola_area(50, 30))