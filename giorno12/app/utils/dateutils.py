from datetime import datetime
import locale

# Imposta locale italiano (una volta sola all'avvio)
try:
    locale.setlocale(locale.LC_TIME, 'it_IT.UTF-8')
except locale.Error:
    try:
        locale.setlocale(locale.LC_TIME, 'it_IT')
    except locale.Error:
        pass  # fallback: nomi in inglese

DAYS = ["lun", "mar", "mer", "gio", "sab", "dom"]

def show_date(date: datetime) -> str:
    now = datetime.now()
    total_seconds = (now - date).total_seconds()

    # Se la data è nel futuro, comportamento di fallback
    if total_seconds < 0:
        return date.strftime('%d/%m/%Y')

    days = (now.date() - date.date()).days
    hm = date.strftime('%H:%M')  # ore:minuti

    if total_seconds < 600:            # < 10 minuti
        return 'poco fa'

    if days == 0:                       # oggi
        return f'alle {hm}'

    if days == 1:                       # ieri
        return f'ieri alle {hm}'

    if days < 7:                        # 2–6 giorni fa
        return f'{DAYS[date.weekday()]} alle {hm}'

    return date.strftime('%d/%m/%Y')    # oltre una settimana