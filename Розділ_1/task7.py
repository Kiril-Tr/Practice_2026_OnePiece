students = [
    {"name": "Oleg", "surname": "Bondar", "grades": [85, 90, 78, 92, 88]},
    {"name": "Anna", "surname": "Koval", "grades": [95, 92, 98, 90, 95]},
    {"name": "Ivan", "surname": "Tkach", "grades": [70, 75, 72, 68, 74]}
]

print(f"{'Name':<10} {'Surname':<10} {'Grades':<20} {'Avg':<6}")
print("-" * 50)

subject_sums = [0] * 5

for s in students:
    avg = sum(s["grades"]) / len(s["grades"])
    grades_str = " ".join(map(str, s["grades"]))
    
    for i in range(5):
        subject_sums[i] += s["grades"][i]
    
    print(f"{s['name']:<10} {s['surname']:<10} {grades_str:<20} {avg:.1f}")

print("-" * 50)

n = len(students)
group_avgs = [x / n for x in subject_sums]
group_avgs_str = " ".join([f"{x:.1f}" for x in group_avgs])

print(f"{'Group Avg':<21} {group_avgs_str}")