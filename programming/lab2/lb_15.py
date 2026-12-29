f = open("text.txt", "w", encoding="utf-8")

s = input()

while s != "":
    f.write(s + "\n")
    s = input()
    
f.close()




try:
    f = open("text.txt", "r", encoding = "utf-8")
    s = f.read()
    f.close()
    
    kol_sim = len(s.replace("\n", "").replace("\r", ""))
    kol_str = len(s.splitlines())
    
    print(kol_sim, kol_str)
    
except FileNotFoundError:
    print("Файл не найден")

except Exception:
    print("Ошибка при чтении файла")