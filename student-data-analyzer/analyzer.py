import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Name": ["Sonu", "Rahul", "Amit", "Neha"],
    "Marks": [85, 90, 78, 88]
}

df = pd.DataFrame(data)

print("Student Data:")
print(df)

print("\nAverage Marks:", df["Marks"].mean())

plt.bar(df["Name"], df["Marks"])
plt.title("Student Marks")
plt.xlabel("Students")
plt.ylabel("Marks")

plt.show()