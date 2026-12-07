summa = int(input("Summani kiriting: "))

besh = summa // 50000
summa = summa % 50000

on = summa // 10000
summa = summa % 10000

bir = summa // 1000

print(f"50 000 so'mlik: {besh} ta")
print(f"10 000 so'mlik: {on} ta")
print(f"1 000 so'mlik: {bir} ta")