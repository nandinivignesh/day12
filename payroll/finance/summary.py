from finance import income
from finance import expenses
from datetime import datetime

def generate_summary():
    
    total_income = income.get_total_income()
    total_expenses = expenses.get_total_expenses()
    savings = total_income - total_expenses
    current_month_year = datetime.now().strftime('%B %Y')

    print(f"\n--- Financial Summary for {current_month_year} ---")
    print(f"Total Income: ${total_income:.2f}")
    print(f"Total Expenses: ${total_expenses:.2f}")
    print(f"Net Savings: ${savings:.2f}")
    

def view_data():
  
    print("\n--- Income Records ---")
    incomes = income._load_income_data()
    if incomes:
        for entry in incomes:
            print(f"{entry['date']} | ${entry['amount']:.2f} | {entry['category']}")
    else:
        print("No income records found.")

    print("\n--- Expense Records ---")
    expenses_data = expenses._load_expenses_data()
    if expenses_data:
        for entry in expenses_data:
            print(f"{entry['date']} | ${entry['amount']:.2f} | {entry['category']} | {entry['description']}")
    else:
        print("No expense records found.")
   