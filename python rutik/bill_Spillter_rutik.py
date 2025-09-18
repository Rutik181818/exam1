print("Welcome to the Bill Splitter App!")

while True:
    
    bill_amount = float(input("Enter total bill amount: "))
    people = int(input("Enter number of people: "))
    tip_percentage = int(input("Enter tip percentage (0/5/10/15/20): "))

    
    if people <= 0:
        print("Error: Number of people must be greater than 0.\n")
        continue
  
   


    tip_amount = bill_amount * (tip_percentage / 100)
    total_bill = bill_amount + tip_amount
    each_pay = total_bill / people


    print("Tip Amount:", tip_amount)
    print("Total Bill (with Tip):", total_bill)
    print("Each person should pay:", each_pay)

    again = input("Would you like to calculate another bill? (y/n): ")
    if again.lower() != 'y':
        print("Thank you for using the Bill Splitter App!")
        break
    print("...")