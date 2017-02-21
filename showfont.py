import sys
import os.path
import tkinter
from math import sin

#
# Einstellungen
#
scale = 2               # Vergrößerungsfaktor für die Anzeige
winwidth = 256          # Fenstergröße x
winheight = 64          # Fenstergröße y

#
# Funktion Font-File einlesen
#
def getFont():
    # Prüfung Kommandozeilenparameter Font-File
    if len(sys.argv) > 1:
        filename = sys.argv[1]
        # wenn Font-File existiert
        if os.path.isfile(filename) :
            # Font-File als Byte-Array einlesen
            font = open(sys.argv[1], "rb").read()
        else:
            print('Das Font-File "'+filename+'" existiert nicht.')
            sys.exit(2)
    else:
        print('Es muss ein Font-File als Parameter übergeben werden.')
        sys.exit(1)
    return font

#
# Font-File auf dem Bildschirm ausgeben
#
def showFont(font):
    #
    # gibt einen Pixel mit Scalierung aus
    #
    def putPixel(char, row, col, scale):
        img.put('#000000', (1, 1))

    # TK Fenster öffnen
    master = tkinter.Tk()
    w = tkinter.Canvas(master, width=winwidth*scale, height=winheight*scale, bg='white', bd=0)
    w.pack()
    img = tkinter.PhotoImage(width=winwidth*scale, height=winheight*scale)
    w.create_image((winwidth*scale/2, winheight*scale/2), image=img, state='normal')

    # durch den Zeichensatz loopen
    for char in range(256):
        for row in range(16):
            line = font[char*row]
            for col in range(8):
                if line & (col+1):
                    putPixel(char, row, col, scale)



    for x in range(4 * winwidth*scale):
        y = int(winheight*scale/2 + winheight*scale/4 * sin(x/80.0))
        img.put("#000000", (x//4,y))

    tkinter.mainloop()

# Font-File laden
font = getFont()
showFont(font)
