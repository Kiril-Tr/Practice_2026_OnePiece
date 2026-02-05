import pandas as pd

data = {
    "Name": ["Oleg", "Anna", "Ivan"],
    "Surname": ["Bondar", "Koval", "Tkach"],
    "Math": [85, 95, 70],
    "Physics": [90, 92, 75],
    "History": [78, 98, 72],
    "Bio": [92, 90, 68],
    "English": [88, 95, 74]
}
pd.DataFrame(data).to_csv("students.csv", index=False)

df = pd.read_csv("students.csv")
subjects = ["Math", "Physics", "History", "Bio", "English"]

df["Student_Avg"] = df[subjects].mean(axis=1)

print(df)
print("\nGroup Averages:")
print(df[subjects].mean())