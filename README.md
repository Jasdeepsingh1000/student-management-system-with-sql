🔷 1. Technology Used
Python for the user interface and input/output operations
SQLite (sqlite3 module) for storing data permanently in a local database file
No external installations are needed since SQLite comes built into Python
2. Database Structure
I created a table named students_data with columns:
sid (primary key)
name
class
rollno 
hindi
english
maths
sst
science
This stores personal details and academic marks.
3.(Features of My System)
✔ (A) Insert Student Data
The program asks the user to enter:
Name
Class
Roll number
Marks of 5 subjects
Then the data is inserted into the SQLite database.
B. Retrieve Student Data
By entering a roll number:
The system fetches the student's entire record
It calculates:
Total = sum of all subject marks
Percentage = (total / 500) × 100
Based on percentage, it assigns a grade:
A, B, C, D, E, F, or Fail
C. Update Data
The user can update:
Name
Class
Roll no
Any subject mark
An update query is executed in the database.
✔ D. Delete Data
A student’s record can be deleted by entering:
Class
Roll number
This removes the entry from the database.
🔷 4. Program Structure
The program works using a continuous while loop with a menu, allowing multiple operations until the user exits.
5. Learning Outcomes
Through this project, I learned:
How to connect Python with a database
CRUD operations in SQLite
How to design a database table
Exception-free input handling
Menu-driven program logic
Basic data processing and grading system
Overall, this project is useful for schools, tutors, and small institutions to maintain student records in a digital way.”









