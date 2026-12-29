try:
    f = open("file2.txt", "r", encoding="utf-8")
    s = f.read()
    f.close()
    
    f = open("file1.txt", "a", encoding="utf-8")
    f.write(s)
    f.close()
    
except FileNotFoundError:
    print("Один из файлов не найден")

except Exception:
    print("Ошибка при работе с файлами")