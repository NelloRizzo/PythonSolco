def power(base, exp):
    """
    Calcola la potenza del numero 'base' elevato all'esponente 'exp'
    """
    result = 1
    for i in range(0, exp):
        result *= base
    return result


b = 2
e = 3

print(f"{b}^{e} = {power(b,e)} == {b ** e}")


def fact(n):
    """
    Calcola il fattoriale di n (n!)
    """
    result = 1
    for i in range(2, n + 1):
        result *= i  # result = result * i
    return result


print(f"Fattoriale di 6 = {fact(6)}")


def fibonacci(n):
    """
    Dato n restituisce il numero di fibonacci per n
    """
    if n < 2:
        return n
    else:
        a = 0
        b = 1
        for i in range(2, n + 1):
            # b è il numero di fibonacci precedente a 'n'
            # a è il numero di fibonacci precedente a 'b'
            a, b = b, a + b
        return b

for i in range(0, 1000):
    print(f"{i} -> {fibonacci(i)}")