pomiary = []
#    {"godzina": "08:00", "temp": -2.5},
#    {"godzina": "10:00", "temp": 0.0},
#    {"godzina": "12:00", "temp": None},
#    {"godzina": "14:00", "temp": 4.0},
#]
suma = 0
poprawne = 0
pominiete = 0
for pomiar in pomiary:
    if pomiar["temp"] is None:
        pominiete += 1
    else: 
        suma += pomiar["temp"]
        poprawne += 1
if poprawne == 0:
    print("brak poprawnych odczytow")
else:
    print("srednia temperatura:", suma/poprawne)
print("Poprawne:", poprawne)
print("Pominiete:", pominiete)