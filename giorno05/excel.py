import openpyxl

workbook = openpyxl.load_workbook("clienti.xlsx")
worksheet = workbook.active
f4 = worksheet["F4"].value
print(f4)

worksheet["M1"].value = "Formula"
worksheet["N1"] = "=sum(f:f)"

row = 1
while True:
    c = worksheet["F1"].offset(row)
    v = c.value
    print(v)
    if v == None:
        break
    c.value = v.replace(".", ",")
    row += 1

workbook.save("test.xlsx")
val = worksheet["N1"].value
print(val)
