def svenska_till_rövarspråk(text):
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

def huvudprogram():
    while True:
        print("Detta är rövarspråksöversättaren. Vad vill du göra?")
        print("1. Översätta från svenska till rövarspråket")
        print("2. Avsluta programmet")
        val = input("")

        if val == "1":
            text = input("Vad vill du översätta?")
            översättning = svenska_till_rövarspråk(text)
            print("Översättning: ", översättning)

        elif val == "2":
            break

        else:
            print("Du behöver välja 1 eller 2")

huvudprogram()