#file_handle = open("E:\\Codice\\Corsi\\Access2Python\\giorno05\\text_file.txt", "r", encoding="utf-8") # E:\Codice\Corsi\Access2Python\giorno05\text_file.txt
#content = file_handle.read()
#file_handle.close()

#print(content)

with open("E:\\Codice\\Corsi\\Access2Python\\giorno05\\text_file.txt", "r", encoding="utf-8") as f:
    content = f.read()
    
print(content)

with open("../copia.txt", "w", encoding="utf-8") as f:
    f.write(content.upper())

