import random
#urob zoznam
#vyber poziciu,nahodne
#odober nulu#
vyhra = 0
prehra = 0
dvere = [0,1,0]
for i in range(10):
    random.shuffle(dvere)
    volba = random.choice(dvere)
    if volba == 1:
        vyber = 0
    else:
        vyhra += 1
        vyber = 0

print(vyhra/10 * 100)