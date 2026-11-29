names = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
cisla = []


def spracuj_cisla():
    for meno in names:
        f = open("C:\\Users\\annak\\Desktop\\dekoder\\cislo\\" + meno + ".txt", "r")
        for line in f:
            line = line.rstrip("\n")
            cisla.append(line)
        f.close()


def vykresli_cislo(number):
    for riadok in range(7):
        vystup = []
        for cifra in str(number):
            temp = int(cifra)
            vystup.append(cisla[temp][riadok])
        print(" ".join(vystup))


spracuj_cisla()
vykresli_cislo(6666666666)
