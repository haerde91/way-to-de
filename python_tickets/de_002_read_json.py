#ladownaie json
import json
with open ("python_tickets/pomiary.json") as file: #ootwarcie jako file
    pomiary = json.load(file) #przepisanie zawartosci do pomiary
#ladowanie json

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