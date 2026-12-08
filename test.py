
def svenska_till_rovarsprak(text):
    resultat = ""
    vokaler = "aeiouyåäö"

    for bokstav in text:
        if bokstav.lower() in vokaler:
            resultat += bokstav
        elif bokstav.isalpha():
            resultat += bokstav + "o" + bokstav.lower()
        else:
            resultat += bokstav

    return resultat


def rovarsprak_till_svenska(text):
    resultat = ""
    i = 0

    vokaler = "aeiouyåäö"

    while i < len(text):
        bokstav = text[i]

        if bokstav.lower() in vokaler or not bokstav.isalpha():
            resultat += bokstav
            i += 1
        else:
            resultat += bokstav
            i += 3

    return resultat


def huvudprogram():
    print("Välkommen till rövarspråksöversättaren!")
    print("1. Svenska till rövarspråket")
    print("2. Rövarspråket till svenska")

    val = input("Välj översättning (1 eller 2): ")

    text = input("Skriv texten du vill översätta: ")

    if val == "1":
        oversattning = svenska_till_rovarsprak(text)
        print("Översättning:", oversattning)

    elif val == "2":
        oversattning = rovarsprak_till_svenska(text)
        print("Översättning:", oversattning)

    else:
        print("Ogiltigt val!")


huvudprogram()
