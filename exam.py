print("Welcome to the Bill Splitter App!")
total_bill = int(input("Please enter the total bill amount: "))
people = int(input("Please enter the number of people : "))     
tip_percentage = int(input("Please enter the tip percentage you would like to give: "))


if people <= 0:
    print("Number of people must be greater than zero.")
else:
    if total_bill <= 0:
        print("Error: Total bill amount cannot be negative.")
    bill = float(input("Enter bill amount: "))
    people = int(input("Enter number of people: "))
tip = float(input("Enter tip percentage: "))

tip_amount = (tip / 100) * bill
total = bill + tip_amount

print("Tip amount:", tip_amount)
print("Total amount:", total)
print("Each person should pay:", total / people)

while True:
    print("Would you like to split the bill again? (yes/no)")
    choice = input()
    if choice == "yes":
        bill = float(input("Enter bill amount: "))
        people = int(input("Enter number of people: "))
        tip = float(input("Enter tip percentage: "))

        tip_amount = (tip / 100) * bill
        total = bill + tip_amount

        print("Tip amount:", tip_amount)
        print("Total amount:", total)
        print("Each person should pay:", total / people)
    elif choice == "no":
        print("Thank you for using the Bill Splitter App!")
        break
    else:
        print("Invalid choice. Please enter 'yes' or 'no'.")