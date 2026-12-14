list = [numero for numero in range(1, 1000001) if numero % 2 == 0]

print(len(list))
print(list)

alphabet = [chr(ord("A") + n) for n in range(0, 26)]
print(alphabet)
alphabet = [chr(ord("a") + n) for n in range(0, 26)]
print(alphabet)

from random import randint

rl = [randint(1, 100) for n in range(1, 100)]
print(rl)

rl = [
    {
        "indice": n,
        "numero": randint(1, 100),
        "carattere": chr(ord("A") + randint(0, 25)) * 7,
    }
    for n in range(1, 100)
]
print(rl)

for i, v in enumerate(rl):
    print(i, end="\t")
    print(v)

mat = [[1, 2, 3], [4, 5, 6]]
"""
1   2   3
4   5   6
"""
print(mat)
tam = [[riga[i] for riga in mat] for i in range(0, len(mat) + 1)]
print(tam)
