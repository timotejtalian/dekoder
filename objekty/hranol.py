class Obdlznik:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    
    def obvod(self):
        return str(2 * (self.a + self.b))
    
    def obsah(self):
        return str(self.a * self.b)

    def __str__(self):
        return f"Obdlznik s obvodom {self.a} a obsahom {self.b}"


a = Obdlznik(3,2)
b = Obdlznik(4,3)

c = Obdlznik(a.obvod(), a.obsah())
print(c)