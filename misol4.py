fan1_baho = float(input("Birinchi fan bahosini kiriting: "))
fan2_baho = float(input("Ikkinchi fan bahosini kiriting: "))
fan3_baho = float(input("Uchinchi fan bahosini kiriting: "))
fan4_baho = float(input("To'rtinchi fan bahosini kiriting: "))

oqish = (fan1_baho + fan2_baho + fan3_baho + fan4_baho) / 4
print(f"O'rtacha baho: {oqish:.2f}")

oqish = round(oqish, 2)
print(f"Yaxlitlangan o'rtacha baho: {oqish}")