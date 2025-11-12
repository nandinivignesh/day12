
import math

def calculate_gross_salary(hours_worked, hourly_rate):
   
    regular_hours = min(hours_worked, 40)
    overtime_hours = max(0, hours_worked - 40)
    
    regular_pay = regular_hours * hourly_rate
    overtime_pay = overtime_hours * (hourly_rate * 1.5)
    
    gross_salary = regular_pay + overtime_pay
    # Use math.ceil to round up for demonstration, if needed, otherwise use regular addition
    return math.ceil(gross_salary) 
