import sys
import os.path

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

# Font-File laden
font = getFont()
showFont(font)
