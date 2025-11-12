def calculate_tax(gross_salary):
   
    if gross_salary < 2000:
        tax_rate = 0.05  # 5% tax
    elif gross_salary < 5000:
        tax_rate = 0.10  # 10% tax
    else:
        tax_rate = 0.15  # 15% tax
        
    tax_amount = gross_salary * tax_rate
    return round(tax_amount, 2)
