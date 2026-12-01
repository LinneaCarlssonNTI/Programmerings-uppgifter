def dela_nota(totalt, antal_personer):
    return totalt / antal_personer

try:
    totalt = float(input("Hur mycket blev notan?"))
    antal_personer = int(input("Hur många ska dela på notan?"))
    per_person = dela_nota(totalt, antal_personer)
    print("Varje person ska betala", per_person, "kr")

except ValueError:
    print("Du behöver skriva siffror")

except ZeroDivisionError:
    print("Någon måste betala notan. Vi kan inte dela den på noll")

