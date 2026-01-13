import sqlite3
import pandas as pd

conn = sqlite3.connect("database.sqlite")

conn.execute("""
CREATE TABLE seriousstudents (
    id INTEGER PRIMARY KEY,
    name TEXT,
    class TEXT,
    marks INTEGER
)
""")

students = [
    (1, "Alice", "5A", 85),
    (2, "Bob", "5B", 75),
    (3, "Charlie", "5A", 85),
    (4, "David", "5C", 90),
    (5, "Eva", "5B", 75),
    (6, "Frank", "5A", 60)
]

conn.executemany("INSERT INTO seriousstudents VALUES (?, ?, ?, ?)", students)
conn.commit()

print("All Students:\n", pd.read_sql("SELECT * FROM seriousstudents", conn), "\n")

print("Distinct Marks:\n", pd.read_sql("SELECT DISTINCT marks FROM seriousstudents", conn), "\n")

print("Ordered by Marks:\n", pd.read_sql("SELECT * FROM seriousstudents ORDER BY marks DESC", conn), "\n")

print("Average Marks by Class:\n", pd.read_sql("SELECT class, AVG(marks) AS avg_marks FROM seriousstudents GROUP BY class", conn), "\n")

print("Total, Max and Min Marks:\n", pd.read_sql("SELECT SUM(marks) AS total, MAX(marks) AS max_marks, MIN(marks) AS min_marks FROM seriousstudents", conn), "\n")

conn.close()
