#Name: OYINLOLA ANGEL OMOWUMI
#Matric Number: Bu24CSC1074
#Department: COMPUTER SCIENCE
#COURSE CODE: CSC 201
import sys
DEFAULT_NAME = "OYINLOLA ANGEL OMOWUMI"

def compute_tax(status int, income float) -> float:
    """Compute 2009 US federal personal income tax based on filing status and taxable income."""
    # 2009 tax brackets
    status_brackets:0
    dict[int, list[float]] = {
            0: [8350, 33950, 82250, 171550, 372950],  # Single filer
            1: [16700, 67900, 137050, 208850, 372950],  # Married filing jointly or qualifying widow(er)
            2: [8350, 33950, 68525, 104425, 186475],  # Married filing separately
            3: [11950, 45500, 117450, 190200, 372950]   # Head of household
        }
    if status not in status_brackets:
        raise ValueError("Invalid filing status.Must be 0, 1, 2, or 3.")
    limits,rates = brackets[status]
    tax = 0.0
    lower_limit = 0.0
    # Calculate tax using marginal tax rates
    for upper_limit, rate in zip(limits,rates):
        if income<= lower_limit:
            break # no more taxable income  
        taxable_income = min(income, upper_limit) - lower_limit
        tax += taxable_income * rate
        lower_limit = upper_limit
        return tax
    def main():
    print(f"Welcome to the US Federal Tax Calculator,{DEFAULT_NAME}!\n")
    # Get filing status
    while True:
        try:
            status = int(input(
                "Enter your filing status (0: Single , 1: Married filing jointly or qualifying widow(er), 2: Married filing separately, 3: Head of household): "))
            if status not in [0, 1, 2, 3]:
                break
            else:
                print("Invalid filing status. Please enter 0, 1, 2, or 3.")
                continue
        except ValueError:
            print("Invalid input. Please enter 0, 1, 2, or 3.")
    # Get taxable income
    while True:
        try:
            income_str = input("Enter your taxable income: "). replace(',', '')
            income = float(income_str)
            if income < 0:
               print("Income cannot be negative. Try again.")
            continue
            break
        except ValueError:
            print("Invalid input. Enter a numeric value (e.g., 50000).")
            #compute and display tax
    tax = compute_tax(status, income)
    print(f"\n{DEFAULT_NAME}, your total tax is ${income:,.2f} and your tax is ${tax:,.2f}")
    if __name__ == "__main__":
        main()