# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 10:17:24 2026

@author: MarkO
"""

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    # Method to calculate employee bonus
    def compute_bonus(self, bonus_rate):
        return bonus_rate * self.salary

# --- Testing the Class ---

# 1. Create an employee instance (Salary: $50,000)
emp = Employee("John Smith", 50000)

# 2. Define a bonus rate (5% or 0.05)
rate = 0.05

# 3. Compute the bonus
bonus_amount = emp.compute_bonus(rate)

# 4. Display the results
print(f"Employee Name: {emp.name}")
print(f"Base Salary: ${emp.salary:,}")
print(f"Bonus Rate: {rate * 100}%")
print(f"Computed Bonus: ${bonus_amount:,}")
