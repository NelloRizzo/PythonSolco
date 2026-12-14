from lavatrice import *
from washer import Washer
from washer_ex import Washer as WasherEx, WashException
from dryier import Dryier


def procedural():
    lav1 = "Lavatrice 1"
    kg1 = 10

    carica(lav1, kg1)
    lava("Non ricordo la marca", kg1)
    centrifuga(lav1)

    lav2 = "Lavatrice 2"
    kg2 = 15
    carica(lav2, kg2)
    lava(lav2, kg2)
    centrifuga(lav2)
    
    carica("Lavatrice Corretta", 9)
    lava("Lavatrice Corretta", 9)
    centrifuga("Lavatrice Corretta")


def oop():
    lav1 = Washer("Lavatrice 1")
    lav1.load(10)
    lav1.wash()
    lav1.spinning()
    lav1.stop()

    lav2 = Washer("Lavatrice 2")
    lav2.load(15)
    lav2.wash()
    lav2.spinning()
    lav2.stop()


def oop_ex():
    def change_status(w: WasherEx):
        statuses = ["pronta", "caricato", "lavaggio", "centrifuga"]
        print(f"Lavatrice <{w._name}> - Stato: {statuses[w._status]}")

    try:
        lav1 = WasherEx("Lavatrice 1", status_callback=change_status)
        lav1.load(10)
        lav1.wash()
        lav1.spinning()
        lav1.stop()

        lav2 = WasherEx("Lavatrice 2", status_callback=change_status)
        lav2.load(15)
        lav2.wash()
        lav2.spinning()
        lav2.stop()

    except WashException as ex:
        errors = [
            "centrifuga non effettuata",
            "lavaggio non effettuato",
            "bucato non caricato",
            "troppo carico",
            "stato sconosciuto",
        ]
        print(
            f"{ex}:\n\t",
            f"Errore durante l'uso della lavatrice <{ex.washer._name}>: {errors[ex.washer._status]}",
        )
        
        dryier = Dryier("Asciugatrice 1", max=20, status_callback=change_status)
        dryier.load(15)
        dryier.wash()
        dryier.spinning()
        dryier.dry()
        dryier.stop()

        print("Tentativo di usare l'asciugatrice con un ciclo non corretto")
        try:
            dryier.load(15)
            dryier.wash()
            try:
                dryier.dry()
            except:
                print("Tentativo di asciugare prima della centrifuga")
                dryier.spinning()
                dryier.dry()
                
            dryier.stop()
        except WashException as ex:
            print(ex)

print("Lavatrice in stile procedurale")
procedural()
#print("Lavatrice in stile OOP")
#oop()
#print("Lavatrice in stile OOP completo")
#oop_ex()
