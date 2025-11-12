import json
import os
from datetime import datetime

DATA_FILE = 'income.json'

def _load_income_data():
 
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def _save_income_data(data):
   
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def add_income(amount, category):
   
    date_str = datetime.now().strftime('%Y-%m-%d')
    new_entry = {
        'date': date_str,
        'amount': float(amount),
        'category': category
    }
    data = _load_income_data()
    data.append(new_entry)
    _save_income_data(data)
    print(f"Income of {amount} in category '{category}' added successfully on {date_str}.")

def get_total_income():
   
    data = _load_income_data()
    total = sum(entry['amount'] for entry in data)
    return total
