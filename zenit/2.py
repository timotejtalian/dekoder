max_l = []
m = []

try:
    x = int(input()) 
    for i in range(x):
        cislo = int(input())
        max_l.append(cislo)
except EOFError:
    pass

for n in range(0, 2):
    if max_l:  
        z = max(max_l)
        max_l.remove(z)
        m.append(str(z))

print(' '.join(m))
