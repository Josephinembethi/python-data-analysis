import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("students.csv")
print(df)
"""
plt.bar(df["name"], df["marks"])
plt.xlabel("name")
plt.ylabel("marks")
plt.title("Student marks Bar Chart")
plt.show()
"""
#line chart
"""
plt.plot(df["name"], df["marks"],
marker='o')
plt.xlabel("name")
plt.ylabel("marks")
plt.title("Student marks Line Chart")
plt.show()
"""
#histogram
"""
plt.hist(df["marks"], bins=5)
plt.xlabel("marks")
plt.ylabel("Number of Students")
plt.title("marks Distribution Histogram")
plt.show()
"""





course_counts = df["marks"].value_counts()
plt.pie(course_counts, labels=course_counts.index, autopct="%1.1f%%", startangle=90)
plt.title("Distribution of Students by Marks")
plt.show()

