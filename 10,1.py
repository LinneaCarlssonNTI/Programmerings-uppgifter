try:
    ålder = int(input("Hur gammal är du?"))
    årtal = 2026 - ålder
    print("Du är född år", årtal)

except ValueError:
    print("Du måste skriva siffror på hur gammal du är💕")