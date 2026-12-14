def translate(n):
    """
    Dato un numero decimale n, la funzione restituisce la rappresentazione di 'n'
    come stringa.
    Esempio: input -> 123 - output -> centoventitre
    """

    # casi particolari
    if n < 0:  # numero negativo: al momento non gestito
        message = "Negative numbers not allowed"
    elif n == 0:  # zero
        return "zero"
    # tutti gli altri casi
    else:  
        return translate_millions(n)
    return "Out of range"


def translate_units(n):
    units = [
        "",
        "uno",
        "due",
        "tre",
        "quattro",
        "cinque",
        "sei",
        "sette",
        "otto",
        "nove",
        "dieci",
        "undici",
        "dodici",
        "tredici",
        "quattordici",
        "quindici",
        "sedici",
        "diciassette",
        "diciotto",
        "diciannove",
    ]
    return units[n]


def translate_decades(n):
    if n < 20:
        return translate_units(n)
    # es. 87 8 come decina e 7 come unità -> decina = n // 10, unità = n % 10
    dec = [
        "venti",
        "trenta",
        "quaranta",
        "cinquanta",
        "sessanta",
        "settanta",
        "ottanta",
        "novanta",
    ]
    return dec[n // 10 - 2] + translate_units(n % 10)


def translate_hundreds(n):
    if n < 100:
        return translate_decades(n)

    h = n // 100
    d = n % 100
    # if h == 1:
    #    return "cento" + translate_decades(d)
    # else:
    #    return translate_units(h) + "cento" + translate_decades(d)
    return ("" if h == 1 else translate_units(h)) + "cento" + translate_decades(d)


def translate_thousands(n):
    if n < 1000:
        return translate_hundreds(n)

    t = n // 1000
    h = n % 1000

    # if t == 1:
    #    return "mille" + translate_hundreds(h)
    # else:
    #    return translate_hundreds(t) + "mila" + translate_hundreds(h)
    return ("mille" if t == 1 else translate_hundreds(t) + "mila") + translate_hundreds(
        h
    )


def translate_millions(n):
    if n < 1000000:
        return translate_thousands(n)

    m = n // 1000000
    t = n % 1000000
    m_str = "unmilione" if m == 1 else translate_thousands(m) + "milioni"
    return m_str + translate_thousands(t)


for i in range(2000000, 2234567):
    print(f"{i} -> {translate(i)}")
