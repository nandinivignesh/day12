import datetime

def generate_payslip(employee_details, gross_salary, tax_amount):
  
    net_salary = gross_salary - tax_amount
    pay_period = datetime.date.today().strftime("%B %Y")
    
    
    print(f"        PAYSLIP FOR {pay_period}")
   
    print(f"Employee Name: {employee_details['name']}")
    print(f"Hourly Rate:   ${employee_details['hourly_rate']:.2f}")
    print(f"Hours Worked:  {employee_details['hours_worked']:.2f}")
    
    print(f"Gross Salary:  ${gross_salary:.2f}")
    print(f"Tax Deduction: ${tax_amount:.2f}")
   
    print(f"Net Salary:    ${net_salary:.2f}")
  

def generate_salary_summary(employee_details, gross_salary, tax_amount):
   
    net_salary = gross_salary - tax_amount
    return {
        "employee_name": employee_details['name'],
        "gross_salary": gross_salary,
        "tax_deduction": tax_amount,
        "net_salary": net_salary,
        "pay_period": datetime.date.today().strftime("%B %Y")
    }
