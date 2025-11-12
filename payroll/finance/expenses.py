import json
import os
from datetime import datetime

DATA_FILE = 'expenses.json'

def _load_expenses_data():
   
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def _save_expenses_data(data):
    
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def add_expense(amount, category, description):
    
    date_str = datetime.now().strftime('%Y-%m-%d')
    new_entry = {
        'date': date_str,
        'amount': float(amount),
        'category': category,
        'description': description
    }
    data = _load_expenses_data()
    data.append(new_entry)
    _save_expenses_data(data)
    print(f"Expense of {amount} in category '{category}' added successfully on {date_str}.")

def get_total_expenses():
  
    data = _load_expenses_data()
    total = sum(entry['amount'] for entry in data)
    return total
