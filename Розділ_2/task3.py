students_input = [
    {"name": "Oleg", "grades": [85, 90, 85, 92, 78]},
    {"name": "Anna", "grades": [95, 95, 98, 92, 95]},
    {"name": "Ivan", "grades": [70, 75, 70, 68, 74]}
]

result_dict = {}

for s in students_input:
    grades = s["grades"]
    unique_grades = set(grades)
    avg_score = sum(grades) / len(grades)
    
    print(f"{s['name']}: Unique grades -> {unique_grades}")
    result_dict[s["name"]] = avg_score

print("-" * 30)
print("Final Dictionary (Name: Avg):")
print(result_dict)