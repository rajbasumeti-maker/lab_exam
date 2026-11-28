name = input("enter employee name:")
wages = int(input("enter hourly wages:"))
hours = int(input("enter regular working hours:"))
employee_id = int(input("enter employee id:"))

total = wages * hours
print("Regular working wages amount :",total)
amount = total * 1.5

print("employee name:",name)
print("employee id:",employee_id)
print("Hourly wages:",wages)
print("working hours:",hours)
print("Total overtime amount:",amount)
print("Total wages amount:",total + amount)
