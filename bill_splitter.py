bill = float(input("What was the total bill? $"))
tip_percent = float(input("Tip percent?"))
people = int(input("How many people?"))

tip = bill * (tip_percent / 100)
total = bill + tip 
each = total / people

print(f"Tip: ${tip:.2f}")
print(f"Total: ${total:.2f}")
print(f"Each person pays: ${each:.2f}")
