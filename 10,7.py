def skapa_losenord(losenord):
    assert len(losenord) >= 8, "Lösenordet måste vara minst 8 tecken långt."
    assert losenord != "12345678", "Du får inte använda lösenordet 12345678."
    return losenord

try:
    lösenord = input("Skapa ett lösenord: ")
    skapa_losenord(lösenord)
    print("Lösenordet godkändes!")

except AssertionError as fel:
    print("Fel: ", fel)