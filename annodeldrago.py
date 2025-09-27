anno = int(input("Inserisci il tuo anno di nascita: "))

if (2024 - anno) % 12 == 0:
    print("Il tuo anno era l'anno del drago!")
else:
    print("Il tuo anno non era l'anno del drago")