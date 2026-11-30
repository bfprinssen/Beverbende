# psedou code Class voor knopen
# stap 1: maak class Knop
# stap 2: maak een waarde voor de knop (bijv. een label of een actie)
# stap 3: maak een methode wat de actie doet als de knop wordt ingedrukt
# stap 4: maak een methode om de knop te tekenen op het scherm

def waarde(i):
    return i


class Knop:
    def __init__(self, label, actie, text):
        self.label = label
        self.actie = actie
        self.text = text

    def druk_in(self):
        # voer de actie uit
        self.actie()

    def schrijven(self):
        # teken de knop op het scherm met het label
        print(f"[ {self.label} ]")
        print(self.text)


main_knop = Knop("Klik hier", lambda: print(waarde("Actie uitgevoerd!")),
                 "Druk op de knop om een actie uit te voeren.")


main_knop.schrijven()
main_knop.druk_in()
