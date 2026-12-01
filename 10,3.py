try:
    ryggsäck = ["ficklampa", "vattenflaska", "karta", "kompass"]

    val = int(input("Vilket föremål vill du ta fram(0-3)?"))
    print(f"Du tog fram {ryggsäck[val]}")

except (ValueError, IndexError):
    print("Du behöver välja mellan 0-3")

