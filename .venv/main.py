import pandas as pd
import numpy as mp
from student import build_students

raw_rows = [
    {"name": " Amara ", "scores": "92,85,78"},
    {"name": "Leo", "scores": "88,91,73"},
    {"name": "Priya", "scores": "65,72,150"},         
    {"name": "Sam", "scores": "70,not_a_number,60"},  
    {"name": "Amara", "scores": "95,90,88"},          
    {"name": "Jade", "scores": "81,77,84,90"},
]

students, failures = build_students (raw_rows)

print("STUDENTS")
for students in students:
    print(students)

print("\nFAILURES")
for students in students:
    print(failures)

    class Student:
        def_init
    
