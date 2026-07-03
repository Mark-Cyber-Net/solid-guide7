# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 12:22:13 2026

@author: MarkO
"""

class Student:
    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()  # Ensure code is uppercase
        self.enrolled_credits = enrolled_credits

    # Method to compute tuition owed
    def compute_tuition(self):
        if self.district_code == "I":
            rate_per_credit = 250.00
        else:
            rate_per_credit = 500.00
            
        return self.enrolled_credits * rate_per_credit

# --- Testing the Class ---

# 1. Instantiate an in-district student ('I')
student1 = Student("John", "Doe", "I", 12)
tuition1 = student1.compute_tuition()
print(f"Student: {student1.first_name} {student1.last_name}")
print(f"District: {student1.district_code} (In-District)")
print(f"Tuition Owed: ${tuition1:,.2f}\n")

# 2. Instantiate an out-of-district student ('O')
student2 = Student("Jane", "Smith", "O", 15)
tuition2 = student2.compute_tuition()
print(f"Student: {student2.first_name} {student2.last_name}")
print(f"District: {student2.district_code} (Out-of-District)")
print(f"Tuition Owed: ${tuition2:,.2f}")
