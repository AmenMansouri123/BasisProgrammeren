# Simpele rekenmachine

# vraag de gebruiker om twee getallen
getal1 = float(input("Voer het eerste getal in: "))
getal2 = float(input("Voer het tweede getal in: "))

# vraag de gebruiker welke bewerking
bewerking = input("Welke bewerking wil je? (optellen/aftrekken/vermenigvuldigen/delen): ")

# switch-case structuur met if-elif (Python heeft geen echte switch)
if bewerking == "optellen":
    resultaat = getal1 + getal2
elif bewerking == "aftrekken":
    resultaat = getal1 - getal2
elif bewerking == "vermenigvuldigen":
    resultaat = getal1 * getal2
elif bewerking == "delen":
    if getal2 != 0:
        resultaat = getal1 / getal2
    else:
        resultaat = "Kan niet delen door nul"
else:
    resultaat = "Ongeldige bewerking"

print("Resultaat:", resultaat)
