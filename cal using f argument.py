print("\n f argument is the argument in which we can use the variable name to call the function inside the print command \n")

def total_calc(bill_amount,tip_percentage):

    total = bill_amount * (1 + 0.01 * tip_percentage)

    total = round (total,2)

    print(f"Please pay $ {total}")

total_calc(150 , 250)