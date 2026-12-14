intervallo = range(1,10) # crea un elenco [1,2,3,4,5,6,7,8,9]

print("range(1,10)")
for i in intervallo: # FOR i=1 TO 9
    print(i)
    
print("range(1,10,2)") # [1,3,5,7,9]
for i in range(1,10,2): # FOR i=1 TO 10 STEP 2 
    print(i)
    
print("range(10,1,-1)")
for i in range(10,1,-1): # FOR i=10 TO 2 STEP -1
    print(i)
    
print("range con argomenti variabili")
start = 1
stop = 100
step = 5

for i in range(start, stop, step):
    print(i)