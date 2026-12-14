from washer_ex import Washer, WashException
from dryier import Dryier


def change_status(w: Washer):
    statuses = ["pronta", "caricato", "lavaggio", "centrifuga"]
    print(f"Lavatrice <{w._name}> - Stato: {statuses[w._status]}")


def operate(w: Washer):
    print(f"\n*****\nSistema di lavaggio - Inizio a lavorare con {w._name}\n*****")
    try:
        w.load(10)
        w.wash()
        w.spinning()
        w.stop()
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


w1 = Washer("Lavatrice 1", status_callback=change_status)
w2 = Washer("Lavatrice 2", max=6, status_callback=change_status)
d1 = Dryier("Asciugatrice 1", status_callback=change_status)


operate(w1)
operate(w2)
operate(d1)