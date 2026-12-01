def summera_lista(blandad_lista):
    total = 0
    for sak in blandad_lista:
        try:
            total += float(sak)
        except (ValueError, TypeError):
            print("Varning: Ogiltigt värde hoppas över:", sak)
    return total
data = ["10", "25.5", "hej", "5", None, "100"]
print("Summan blev:", summera_lista(data))