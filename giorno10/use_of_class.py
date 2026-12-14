from conto_corrente import ContoCorrente

cc1 = ContoCorrente("000001")
cc2 = ContoCorrente("000002")

cc1.versamento(500)
cc1.prelievo(450)

cc1.dammi_saldo()
cc2.dammi_saldo()

cc2.prelievo(10)

cc2.__saldo = 100_000
cc2.prelievo(100)
cc2.dammi_saldo()
cc2.proprietario = "Archimede"

print(f"Saldo: {cc1.saldo}")
print(f"Saldo: {cc2.saldo}")

cc2.dammi_saldo()

try:
    cc2.codice_fiscale = "ABC"
except:
    print("Si è verificato un problema")
    
cc2.codice_fiscale = "XXXXXX00X00X000X"

