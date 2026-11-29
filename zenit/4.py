a = input().strip().split()
pocet = int(a[0])
u1 = int(a[1])
u2 = int(a[2])

zapasy = []
for i in range(1,pocet + 1):
    zapasy.append(i)
print(zapasy)

if u1 % 2 != 0:
    if u1 + 1 == u2:
        print(1)
        break
if u2 % 2 != 0:
    if u2 + 1 == u1:
        print(1)    
        break


kolo = int(pocet / 2 + 1)
for k in range(kolo):
    for z in zapasy:
        if z == u1 or z == u2:
            if zapasy.index(z) % 2 != 0:

       
    

del zapasy[2]
print(zapasy)