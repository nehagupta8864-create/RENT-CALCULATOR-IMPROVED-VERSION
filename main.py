# RENT CALCULATOR PROGRAM

rent_value= int(input("Enter the value of rent: "))
food_value= int(input("Enter the value of food ordered: "))
electricity_spend= int(input("Enter the value of electricity spend: "))
electricity_per_unit= int(input("Enter the value of electricity per unit: "))

electricity_bill= electricity_spend*electricity_per_unit
persons= int(input("Enter the number of persons living in the room: "))

rent_total= rent_value+food_value+electricity_bill
rent_per_person= rent_total//persons

print(f"Each person will pay: Rs. {rent_per_person}.")

# RENT CALCULATOR PROGRAM(Improved version)

rent_value= int(input("Enter the value of rent: "))
food_value= int(input("Enter the value of food ordered: "))
electricity_spend= int(input("Enter the value of electricity spend: "))
electricity_per_unit= int(input("Enter the value of electricity per unit: "))

electricity_bill= electricity_spend*electricity_per_unit
persons= int(input("Enter the number of persons living in the room: "))

rent_total= rent_value+food_value+electricity_bill
rent_per_person= rent_total//persons

if persons==0:
    print("Number pf persons cannot be zero.")
else:
    print("------------BILL DETAILS------------")
    print(f"Rent: Rs.{rent_value}")
    print(f"Food: Rs.{food_value}")
    print(f"Electricity Bill: Rs.{electricity_bill}")
    print(f"Total Rent: Rs.{rent_total}")
    print(f"Each person will pay: Rs. {rent_per_person}.")

# RENT CALCULATOR PROGRAM(Improved version)

rent_value= float(input("Enter the value of rent: "))
food_value= float(input("Enter the value of food ordered: "))
electricity_spend= float(input("Enter the value of electricity spend: "))
electricity_per_unit= float(input("Enter the value of electricity per unit: "))

electricity_bill= electricity_spend*electricity_per_unit
persons= int(input("Enter the number of persons living in the room: "))

rent_total= rent_value+food_value+electricity_bill
rent_per_person= rent_total//persons

if persons==0:
    print("Number pf persons cannot be zero.")
else:
    print("------------BILL DETAILS------------")
    print(f"Rent: Rs.{rent_value: .2f}")
    print(f"Food: Rs.{food_value: .2f}")
    print(f"Electricity Bill: Rs.{electricity_bill: .2f}")
    print(f"Total Rent: Rs.{rent_total: .2f}")
    print(f"Each person will pay: Rs. {rent_per_person: .2f}.")
