# -*- coding: utf-8 -*-
"""
Created on Fri Jul  3 12:22:55 2026

@author: MarkO
"""

class Student:
    # Class dictionary mapping district codes to their respective credit hour rates
    TUITION_RATES = {
        "I": 250.00,  # In-District
        "O": 500.00,  # Out-of-District
        "X": 800.00,  # International
        "G": 250.00,  # Reciprocity (same as In-District)
    }

    def __init__(self, first_name, last_name, district_code, enrolled_credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.enrolled_credits = enrolled_credits

    # Method to compute tuition owed using the dictionary
    def compute_tuition(self):
        # Use .get() to find the rate, defaulting to 500.00 if code is unrecognized
        rate_per_credit = self.TUITION_RATES.get(self.district_code, 500.00)
        return self.enrolled_credits * rate_per_credit


# --- Testing the Class ---

# Instantiate one student for each district code
students = [
    Student("John", "Doe", "I", 12),
    Student("Jane", "Smith", "O", 15),
    Student("Ali", "Khan", "X", 9),
    Student("Maria", "Garcia", "G", 14),
]

# Display data and tuition for each student
for s in students:
    tuition = s.compute_tuition()
    print(f"Student: {s.first_name} {s.last_name}")
    print(f"District Code: {s.district_code}")
    print(f"Credits: {s.enrolled_credits}")
    print(f"Tuition Owed: ${tuition:,.2f}")
    print("-" * 30)
