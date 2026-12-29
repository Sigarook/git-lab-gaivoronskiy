f = open("people.txt", "r", encoding="utf-8")

d = {}

for s in f:
    a = s.split()
    fam = a[4]
    info = " ".join(a[:4]+a[5:])
    
    if fam not in d:
        d[fam] = []
    
    d[fam].append(info)

f.close()

g = open("result.txt.", "w", encoding="utf-8")

for fam in sorted(d):
    g.write(fam + "\n")
    g.write(str(len(d[fam])) + "\n")

    for info in d[fam]:
        g.write(info + "\n")
    
g.close()

    
