week-02/week_02.py

# week_02.py
# Week 02 – if-statements oefenen

# Vraag de gebruiker om een getal in te voeren
getal = float(input("Voer een getal in: "))

# Controleer of het getal positief, negatief of nul is
if getal > 0:
    print("Het getal is positief.")
elif getal < 0:
    print("Het getal is negatief.")
else:git status 
    print("Het getal is nul.")

# Extra oefening: toon of het even of oneven is (alleen als het een geheel getal is)
if getal % 1 == 0:  # controleer of het een geheel getal is
    if int(getal) % 2 == 0:
        print("Het getal is even.")
    else:
        print("Het getal is oneven.")