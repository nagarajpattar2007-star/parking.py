v_type = input ("Enter vehicle type(two wheeler/four wheeler/heavy): ")
hours = int(input("Enter number of hours parked: "))

rates = {"two wheeler": 20, "four wheeler": 50, "heavy": 100}
fee = rates.get(v_type, 0) * hours

print (f"vehicle type: {v_type}")
print (f"Parking duration: {hours} hours")
print (f"Total parking: Rs{fee} ")