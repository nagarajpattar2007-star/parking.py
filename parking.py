v_num = input("Enter vehicle number: ")
v_type = input("Enter vehicle type (Two-wheeler/Four-wheeler/Heavy): ")
hours = int(input("Enter parking hours: "))

rates = {"Two-wheeler": 20, "Four-wheeler": 50, "Heavy": 100}
fee = rates.get(v_type, 0) * hours

print(f"Number: {v_num} | Type: {v_type} | Hours: {hours} | Total Fee: Rs. {fee}")