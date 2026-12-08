def celsius_till_kelvin(celsius):
    if celsius < -273.15:
        raise ValueError("Temperaturen kan inte vara lägre än absoluta nollpunkten")
    return celsius + 273.15

try:
    temeratur = float(input("Ange temperatur i Celsius: "))
    kelvin = celsius_till_kelvin(temeratur)
    print("Temperaturen i Kelvin är: ", kelvin)
    
except ValueError as fel:
    print("Fel:", fel)
