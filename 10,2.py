while True:
    try:
        tal = int(input("Ange ett heltal:"))
        break
    except ValueError:
        print("Ogiltigt svar, prova igen")

print(tal)