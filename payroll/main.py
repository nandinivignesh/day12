# from payroll import employee, salary, tax, payslip

# def process_payroll(name, hours, rate):
    
#     # 1. Get employee details
#     employee_data = employee.get_employee_details(name, hours, rate)
    
#     # 2. Calculate gross salary
#     gross_pay = salary.calculate_gross_salary(
#         employee_data['hours_worked'], 
#         employee_data['hourly_rate']
#     )
    
#     # 3. Calculate tax
#     tax_deduction = tax.calculate_tax(gross_pay)
    
#     # 4. Generate payslip
#     payslip.generate_payslip(employee_data, gross_pay, tax_deduction)
    
#     # 5. Generate summary (optional, for internal use)
#     summary = payslip.generate_salary_summary(employee_data, gross_pay, tax_deduction)
#     print("Summary Data:", summary)

# if __name__ == "__main__":
#     # Example usage with some data
#     print("Processing payroll for John Doe...")
#     process_payroll("John Doe", 45, 20) # 45 hours worked at $20/hr

#     print("\nProcessing payroll for Jane Smith...")
#     process_payroll("Jane Smith", 35, 25) # 35 hours worked at $25/hr

# from weather import cli

# if __name__ == "__main__":
#     cli.main()

from finance import income
from finance import expenses
from finance import summary
import os

def main_menu():
   
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Summary")
    print("4. View All Records")
    print("5. Exit")
  
    choice = input("Enter your choice: ")
    return choice

def main():
   
    # Ensure data files are initialized (handled within the modules)
    while True:
        choice = main_menu()
        if choice == '1':
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category (e.g., Salary, Freelance): ")
                income.add_income(amount, category)
            except ValueError:
                print("Invalid amount. Please enter a number.")
        elif choice == '2':
            try:
                amount = float(input("Enter amount: "))
                category = input("Enter category (e.g., Food, Travel, Shopping): ")
                description = input("Enter description: ")
                expenses.add_expense(amount, category, description)
            except ValueError:
                print("Invalid amount. Please enter a number.")
        elif choice == '3':
            summary.generate_summary()
        elif choice == '4':
            summary.view_data()
        elif choice == '5':
            print("Exiting finance tracker. Goodbye!")
            break
        else:
            print("Invalid choice, please try again.")

if __name__ == "__main__":
    # Create the 'finance' package directory if it doesn't exist (for running main.py from the parent directory)
    if not os.path.exists('finance'):
        os.makedirs('finance')
    
    # Change to the 'finance' directory so data files are created there
    os.chdir('finance') 
    main()
