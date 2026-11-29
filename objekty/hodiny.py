import tkinter as tk
from datetime import datetime
win = tk.Tk()
win.title('Digi hodinky')
canvas = tk.Canvas(win, height = 500, width = 1260, bg = 'black')
canvas.pack()

class Palicka:
    def __init__(self, canvas, x, y, dx, dy, color,out):
        self.id = canvas.create_rectangle(x,y,x+dx,y+dy, fill = color, outline = out)
        self.canvas = canvas
    
    def on(self):
        self.canvas.itemconfig(self.id, state = 'normal')

    def off(self):
        self.canvas.itemconfig(self.id, state = 'hidden')

class Segment:

    def __init__(self,canvas,x,y,s,b,color,out):
        self.sticks = []
        self.sticks.append(Palicka(canvas, x+s,y,b,s,color,out))
        self.sticks.append(Palicka(canvas, x+s+b,y+s,s,b,color,out))
        self.sticks.append(Palicka(canvas, x+s,y+s+b,b,s,color,out))
        self.sticks.append(Palicka(canvas, x,y+s,s,b,color,out))
        self.sticks.append(Palicka(canvas, x+s+b,y+s+b+s,s,b,color,out))
        self.sticks.append(Palicka(canvas, x+s,y+s+s+b+b,b,s,color,out))
        self.sticks.append(Palicka(canvas, x,y+s+b+s,s,b,color,out))
        self.canvas = canvas

    def showall(self):
        for s in self.sticks:
            s.on()
    def hideall(self):
        for s in self.sticks:
            s.off()

    def show(self,number):
        if number == 0:
            self.showall()
            self.sticks[2].off()
        elif number == 1:
            self.hideall()
            self.sticks[1].on()
            self.sticks[4].on()
        elif number == 2:
            self.showall()
            self.sticks[4].off()
            self.sticks[3].off()
        elif number == 3:
            self.showall()
            self.sticks[3].off()
            self.sticks[6].off()
        elif number == 4:
            self.hideall()
            self.sticks[2].on()
            self.sticks[4].on()
            self.sticks[3].on()
            self.sticks[1].on()
        elif number == 5:
            self.showall()
            self.sticks[1].off()
            self.sticks[6].off()
        elif number == 6:
            self.showall()
            self.sticks[1].off()
        elif number == 7:
            self.hideall()
            self.sticks[0].on()
            self.sticks[1].on()
            self.sticks[4].on()
        elif number == 8:
            self.showall()
        elif number == 9:
            self.showall()
            self.sticks[6].off()

segmenty = []
for i in range(6):
    segment = Segment(canvas,100 + (i*160),100,20,80,'darkkhaki', "blue")
    segmenty.append(segment)


def aktualizuj():
    cas = datetime.now()
    hodiny = cas.hour
    minuty = cas.minute
    sekundy = cas.second
    cas = str(hodiny).zfill(2) + str(minuty).zfill(2) + str(sekundy).zfill(2)

    for i in range(len(segmenty)):
        cislo = int(cas[i])
        segmenty[i].show(cislo)

    win.after(1000, aktualizuj)

canvas.create_oval(407, 207, 413, 213, fill='red')
canvas.create_oval(407, 287, 413, 293, fill='red')
canvas.create_oval(727, 207, 733, 213, fill='red')
canvas.create_oval(727, 287, 733, 293, fill='red')

aktualizuj()
win.mainloop()