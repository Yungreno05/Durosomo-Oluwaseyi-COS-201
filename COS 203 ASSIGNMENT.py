# This is my COS203 assignment
Tax_brackets = [
    # Rate 10%
    (0.10, 8350, 16700, 8350, 11950),
    # Rate 15%
    (0.15, 33950, 67900, 33950, 45500),
    # Rate 25%
    (0.25, 82250, 137050, 68525, 117450),
    # Rate 28%
    (0.28, 171550, 208850, 104425, 190200),
    # Rate 33%
    (0.33, 372950, 372950, 186475, 372950),
    # Rate 35% (no upper limit)
    (0.35, float('inf'), float('inf'), float('inf'), float('inf'))
]

def compute_tax(status, income):
    if income < 0:
        return 0.0
    
    tax = 0.0
    prev_limit = 0
    
    for rate, limit_single, limit_joint, limit_separate, limit_head in Tax_brackets:
        if status == 0:
            limit = limit_single
        elif status == 1:
            limit = limit_joint
        elif status == 2:
            limit = limit_separate
        elif status == 3:
            limit = limit_head
        else:
            raise ValueError("Invalid status")
        
        if income <= prev_limit:
            break
        
        taxable_in_bracket = min(income, limit) - prev_limit
        if taxable_in_bracket > 0:
            tax += taxable_in_bracket * rate

             
        prev_limit = limit
    
    return tax

print("2009 U.S. Federal Income Tax Calculator")
print("Filing statuses:")
print("0 - Single")
print("1 - Married Filing Jointly or Qualifying Widow(er)")
print("2 - Married Filing Separately")
print("3 - Head of Household")


while True:
    try:
        status = int(input("\nEnter your filing status (0-3): "))
        if status not in [0, 1, 2, 3]:
            print("Please enter a number between 0 and 3.")
            continue
        break
    except ValueError:
        print("Please enter a valid integer.")

while True:
    try:
        income = float(input("Enter your taxable income: $"))
        if income < 0:
            print("Income cannot be negative. Please try again.")
            continue
        break
    except ValueError:
        print("Please enter a valid number.")

tax = compute_tax(status, income)

print(f"\nYour calculated federal income tax for 2009 is: ${tax:,.2f}")


