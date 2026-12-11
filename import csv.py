import csv

print("1 - lai apskatit stundu sarakstu")
print("2 - lai izmainit stundu sarakstu")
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
        for dienas in saraksts:
            print(dienas)
            denki = float(dienas["1stunda"])
            print(denki)

elif izvele == 3:
    print("pagaidam nekas nav")

else:
    print("ķļuda ludzu ievadit nakamreiz pareizo skaitļi")

with open("Formulas", "r", encoding="utf-8", newline="") as f:
    saraksts = csv.DictReader(f)
    for dienas in saraksts:
        print(dienas)
