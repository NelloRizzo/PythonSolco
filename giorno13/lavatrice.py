def carica(nome: str, kg: int, max: int = 10):
    if kg > max:
        print(f"La lavatrice {nome} non può lavare più di {max} kg di bucato")
    else:
        print(f"La lavatrice {nome} è stata caricata con {kg} kg di bucato")
    
def lava(nome: str, kg: int):
    print(f"La lavatrice {nome} sta lavando {kg} kg di bucato")

def centrifuga(nome: str):
    print(f"La lavatrice {nome} sta effettuando la centrifuga")

