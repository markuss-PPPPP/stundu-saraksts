import csv

Virsraksts = ["diena","1stunda","2stunda","3stunda","4stunda","5stunda","6stunda","7stunda","8stunda","9stunda"]
dati = [
    {}
]


print("1 - lai izmainit stundu sarakstu")
print("2 - lai apskatit stundu sarakstu")
print("3 - lai Reset visu informaciju ")
try:
    izvele = int(input(""))
except:
    print("kļuda ludzu ievadit skaiļi")

if izvele == 1:
    with open("Formulas", "w", encoding="utf-8", newline="") as f:
        saraksts = csv.DictReader(f)

elif izvele == 2:
    with open("Formulas", "r", encoding="utf-8", newline="") as f:
        saraksts = csv.DictReader(f)
        print("Stundu saraksts")
        for dienas in saraksts:
            print(dienas["diena"], dienas["1stunda"], dienas["2stunda"], dienas["3stunda"], dienas["4stunda"], dienas["5stunda"] ,dienas["6stunda"] ,dienas["7stunda"], dienas["8stunda"], dienas["9stunda"],)

elif izvele == 3:
    with open("jauns.csv", "w", encoding="utf-8", newline="") as f:
        rakstitajs = csv.DictWriter(f, fieldnames=Virsraksts)
        rakstitajs.writeheader()
        rakstitajs.writerows(dati)


else:
    print("ķļuda ludzu ievadit nakamreiz pareizo skaitļi")
