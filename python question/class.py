#UNIT 1: Python Fundamentals, Strings & Tuples:
#Q1.2 : Text Forensics & Password Policy Auditor


text = input("Enter a paragraph: ")
password = input("Enter password: ")

# Word and sentence count
words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

print("\n--- TEXT REPORT ---")
print("Total Words:", len(words))
print("Total Sentences:", sentences)

# Character breakdown
upper = lower = digits = special = spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special Characters:", special)
print("Spaces:", spaces)

# Palindrome words
print("\nPalindrome Words:")
for word in words:
    clean = word.lower().strip(".,!?")
    if len(clean) > 1 and clean == clean[::-1]:
        print(clean)

# Reverse words
print("\nReversed Words:")
for word in words:
    print(word[::-1], end=" ")

# Masked preview
print("\n\nMasked Preview:")
if "@" in text:
    email = text.split()[0]
    print(email[:2] + "*****")

# Password checking
score = 0

if len(password) >= 10:
    score += 1

if any(ch.isupper() for ch in password) and any(ch.islower() for ch in password):
    score += 1

if any(ch.isdigit() for ch in password):
    score += 1

if any(not ch.isalnum() and not ch.isspace() for ch in password):
    score += 1

if " " not in password:
    score += 1

print("\n--- PASSWORD REPORT ---")
print("Password Strength:", score, "/5")

if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")


   # Q1.3 – Immutable Student Gradebook Analytics

students = []

n = int(input("Enter number of students: "))

for i in range(n):
    roll = int(input("\nEnter Roll Number: "))
    name = input("Enter Name: ")

    marks = []

    for j in range(4):
        m = float(input(f"Enter marks of Subject {j+1}: "))
        marks.append(m)

    students.append((roll, name, tuple(marks)))

# Convert into nested tuple
students = tuple(students)

print("\n--- STUDENT REPORT ---")

results = []

for roll, name, marks in students:

    total = sum(marks)
    percentage = total / 4

    if percentage >= 90:
        grade = 'A'
    elif percentage >= 75:
        grade = 'B'
    elif percentage >= 60:
        grade = 'C'
    elif percentage >= 40:
        grade = 'D'
    else:
        grade = 'F'

    results.append((name, total, percentage, grade))

    print("\nRoll:", roll)
    print("Name:", name)
    print("Total:", total)
    print("Percentage:", percentage)
    print("Grade:", grade)

# Topper and lowest scorer
topper = max(results, key=lambda x: x[2])
lowest = min(results, key=lambda x: x[2])

print("\nClass Topper:", topper[0])
print("Lowest Scorer:", lowest[0])

# Subject averages
print("\nSubject Averages:")

for i in range(4):
    avg = sum(s[2][i] for s in students) / n
    print(f"Subject {i+1}: {avg:.2f}")

# Students passing all subjects
passed = 0

for student in students:
    if all(mark >= 40 for mark in student[2]):
        passed += 1

print("\nStudents Passing All Subjects:", passed)

# Ranking
ranking = sorted(results, key=lambda x: x[2], reverse=True)

print("\n--- RANKING ---")

for name, total, percentage, grade in ranking:
    print(name, percentage, grade)



   # UNIT 2: Python Collections, Modules & Functions
   #Q2.2 – Functional Data Pipeline & Recursive Toolkit


operations = 0

# Recursive Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)


# Recursive Factorial
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)


# Recursive list sum
def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])


# Default arguments
def greet(name="Student"):
    global operations
    operations += 1
    print("Hello", name)


# Keyword arguments
def student(name, age):
    print("Name:", name)
    print("Age:", age)


# Main program
while True:

    print("\n--- MENU ---")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. List Sum")
    print("4. Functions")
    print("5. Data Pipeline")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        n = int(input("Enter number: "))

        for i in range(n):
            print(fibonacci(i), end=" ")

    elif choice == 2:
        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == 3:
        lst = list(map(int, input("Enter numbers: ").split()))
        print("Sum:", list_sum(lst))

    elif choice == 4:
        name = input("Enter name: ")
        greet(name)
        student(age=19, name=name)
        print("Total Operations:", operations)

    elif choice == 5:
        numbers = list(map(int, input("Enter numbers: ").split()))

        # Remove negative numbers
        clean = list(filter(lambda x: x >= 0, numbers))

        # Extract even numbers
        even = list(filter(lambda x: x % 2 == 0, clean))

        # Square numbers
        squared = list(map(lambda x: x*x, even))

        # Apply 10% discount
        discounted = list(map(lambda x: x*0.9, squared))

        print("Original:", numbers)
        print("Cleaned:", clean)
        print("Even Numbers:", even)
        print("Squared:", squared)
        print("Discounted:", discounted)

    elif choice == 6:
        break

    else:
        print("Invalid Choice")


       # Q2.3 – Fault-Tolerant Scientific Calculator & Logger

    import math

history = []

class NegativeSqrtError(Exception):
    pass


def calculator():

    print("\n--- SCIENTIFIC CALCULATOR ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Power")
    print("6. Square Root")
    print("7. Logarithm")
    print("8. Sine")
    print("9. Exit")

    try:

        choice = int(input("Enter choice: "))

        if choice == 9:
            return False

        if choice in [1, 2, 3, 4, 5]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))

            if choice == 1:
                result = a + b

            elif choice == 2:
                result = a - b

            elif choice == 3:
                result = a * b

            elif choice == 4:
                result = a / b

            elif choice == 5:
                result = a ** b

        elif choice == 6:
            a = float(input("Enter number: "))

            if a < 0:
                raise NegativeSqrtError("Negative number!")

            result = math.sqrt(a)

        elif choice == 7:
            a = float(input("Enter number: "))
            result = math.log(a)

        elif choice == 8:
            a = float(input("Enter angle in degrees: "))
            result = math.sin(math.radians(a))

        else:
            print("Invalid Choice")
            return True

        print("Result:", result)
        history.append((choice, result))

    except ValueError:
        print("Invalid input!")

    except ZeroDivisionError:
        print("Cannot divide by zero!")

    except OverflowError:
        print("Number too large!")

    except NegativeSqrtError as e:
        print(e)

    except Exception as e:
        print("Error:", e)

    else:
        print("Calculation completed successfully.")

    finally:
        print("Calculator operation finished.")
        print("Valid Calculations:", len(history))

    return True


while calculator():
    pass

print("\nCalculation History:")
for item in history:
    print(item)
#______________________________________________________________________________________________________________________________________________

    #UNIT 3: Object-Oriented Programming in Python
    #Q3.1 – Multi-Account Banking Application

    class BankAccount:

     total_accounts = 0
    interest_rate = 5

    def __init__(self, acc_no, balance):
        self._acc_no = acc_no
        self.__balance = balance
        self.history = []

        BankAccount.total_accounts += 1

    @staticmethod
    def validate(acc_no):
        return len(str(acc_no)) == 10 and str(acc_no).isdigit()

    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount
            self.history.append("Deposited: " + str(amount))
            print("Deposit Successful")

        else:
            print("Invalid Amount")

    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid Amount")

        elif amount <= self.__balance:
            self.__balance -= amount
            self.history.append("Withdrawn: " + str(amount))
            print("Withdrawal Successful")

        else:
            print("Insufficient Balance")

    def transfer(self, other, amount):

        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            other.__balance += amount

            self.history.append("Transferred: " + str(amount))
            other.history.append("Received: " + str(amount))

            print("Transfer Successful")

        else:
            print("Transfer Failed")

    def show_balance(self):
        print("Account:", self._acc_no)
        print("Balance:", self.__balance)

    @classmethod
    def update_interest(cls, rate):
        cls.interest_rate = rate
        print("Interest Rate Updated")


# Main Program

accounts = {}

while True:

    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Update Interest")
    print("7. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:

        acc = input("Enter 10 digit account number: ")

        if BankAccount.validate(acc) and acc not in accounts:
            balance = float(input("Enter opening balance: "))
            accounts[acc] = BankAccount(acc, balance)
            print("Account Created")

        else:
            print("Invalid or Existing Account")

    elif choice == 2:

        acc = input("Enter account number: ")
        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].deposit(amount)
        else:
            print("Account Not Found")

    elif choice == 3:

        acc = input("Enter account number: ")
        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].withdraw(amount)
        else:
            print("Account Not Found")

    elif choice == 4:

        sender = input("Sender Account: ")
        receiver = input("Receiver Account: ")
        amount = float(input("Enter amount: "))

        if sender in accounts and receiver in accounts:
            accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Account Not Found")

    elif choice == 5:

        acc = input("Enter account number: ")
        if acc in accounts:
            accounts[acc].show_balance()
        else:
            print("Account Not Found")

    elif choice == 6:

        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest(rate)

    elif choice == 7:
        break

    else:
        print("Invalid Choice")

print("Total Accounts:", BankAccount.total_accounts)

#______________________________________________________________________________________________________________________________________________

#Q3.2 – University Employee & Payroll System
class Employee:

    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.department)


class FullTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, salary, hra, da, bonus):
        super().__init__(emp_id, name, department, salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):

    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):

    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


# Creating employees

employees = [

    FullTimeEmployee(101, "Rahul", "IT", 30000, 5000, 3000, 2000),

    PartTimeEmployee(102, "Aman", "HR", 500, 40),

    Intern(103, "Ravi", "IT", 10000, 90)

]

total = 0

print("\n--- MONTHLY PAYROLL REPORT ---")

for emp in employees:

    emp.display_info()

    salary = emp.calculate_salary()

    print("Salary:", salary)
    print("---------------------")

    total += salary

print("Total Payroll Expenditure:", total)


#______________________________________________________________________________________________________________________________________
#UNIT 4: File Handling & Introduction to NumPy

#Q4.1 – Multi-File Log Analyzer & Report Generator
from collections import Counter
from datetime import datetime
import re

# Generate sample log file

with open("server.log", "w") as file:

    for i in range(20):

        if i % 3 == 0:
            level = "ERROR"
        elif i % 3 == 1:
            level = "WARNING"
        else:
            level = "INFO"

        file.write(
            f"2026-12-18 10:{i:02d}:00 {level} Server message {i}\n"
        )


# Read log file

with open("server.log", "r") as file:
    lines = file.readlines()


total_lines = len(lines)
total_words = 0
total_chars = 0

severity = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}

all_words = []

for line in lines:

    total_words += len(line.split())
    total_chars += len(line)

    for level in severity:
        if level in line:
            severity[level] += 1

    words = re.findall(r'\b[a-zA-Z]+\b', line.lower())
    all_words.extend(words)


# Most frequent words

counter = Counter(all_words)
top_words = counter.most_common(5)


# Generate report

with open("report.txt", "w") as file:

    file.write("SERVER LOG ANALYSIS REPORT\n")

    file.write("--------------------------\n")

    file.write(f"Total Lines: {total_lines}\n")
    file.write(f"Total Words: {total_words}\n")
    file.write(f"Total Characters: {total_chars}\n")

    file.write("\nSeverity Count:\n")

    for level, count in severity.items():
        file.write(f"{level}: {count}\n")

    file.write("\nTop 5 Frequent Words:\n")

    for word, count in top_words:
        file.write(f"{word}: {count}\n")


# Append audit log

with open("audit.txt", "a") as file:
    file.write("Executed at: " + str(datetime.now()) + "\n")


print("Log Analysis Completed!")
print("Report saved in report.txt")
print("Audit saved in audit.txt")

#_________________________________________________________________________________________________________________________
#Q4.3 – NumPy Numerical Weather/Sales Matrix Analyzer
import numpy as np

# Generate 120 random values
data = np.random.randint(100, 1000, 120).astype(float)

# Reshape into 30 days and 4 stores
matrix = data.reshape(30, 4)

print("30 Days Data:\n", matrix)

# Weekly view
weekly = matrix.reshape(3, 10, 4)

print("\nWeekly Data:\n", weekly)

# Row-wise statistics
print("\nDaily Total:")
print(np.sum(matrix, axis=1))

print("\nDaily Average:")
print(np.mean(matrix, axis=1))

# Column-wise statistics
print("\nStore Total:")
print(np.sum(matrix, axis=0))

print("\nStore Average:")
print(np.mean(matrix, axis=0))

print("\nStandard Deviation:")
print(np.std(matrix, axis=0))

print("\nHighest Store Index:")
print(np.argmax(np.sum(matrix, axis=0)))

# Extract first week
print("\nFirst Week:")
print(matrix[0:10, :])

# Extract first store
print("\nFirst Store:")
print(matrix[:, 0])

# Find outliers above 90th percentile
threshold = np.percentile(matrix, 90)

outliers = matrix[matrix > threshold]

print("\n90th Percentile:", threshold)
print("Outliers:", outliers)

# Broadcasting: Add 10% tax
taxed = matrix * 1.10

print("\nValues After 10% Tax:")
print(taxed)

# Replace invalid values with column median
matrix[0, 0] = np.nan

medians = np.nanmedian(matrix, axis=0)

for i in range(4):
    matrix[np.isnan(matrix[:, i]), i] = medians[i]

print("\nAfter Replacing Invalid Values:")
print(matrix)

#_____________________________________________________________________________________________________________________
#UNIT 5: Data Manipulation & Visualization using Pandas & Matplotlib
#Q5.1 – End-to-End Sales Data Cleaning & Aggregation
import pandas as pd
import numpy as np

# Creating dataset

data = {

    "Order_ID": range(1, 16),

    "Date": ["2026-12-01"] * 15,

    "Region": [
        "North", "South", "East", "West", "North",
        "South", "East", "West", "North", "South",
        "East", "West", "North", "South", "East"
    ],

    "Category": [
        "Electronics", "Clothing", "Food", "Electronics",
        "Clothing", "Food", "Electronics", "Clothing",
        "Food", "Electronics", "Clothing", "Food",
        "Electronics", "Clothing", "Food"
    ],

    "Product": [
        "Laptop", "Shirt", "Rice", "Phone", "Jeans",
        "Wheat", "Tablet", "Jacket", "Sugar", "Laptop",
        "Shirt", "Rice", "Phone", "Jeans", "Wheat"
    ],

    "Units_Sold": [
        2, 5, np.nan, 3, 4,
        6, 2, 5, 3, 2,
        4, 6, 3, np.nan, 5
    ],

    "Unit_Price": [
        50000, 800, 50, 20000, 1200,
        40, 15000, 1800, 45, 50000,
        800, 50, 20000, 1200, 40
    ]
}

df = pd.DataFrame(data)

# Add two duplicate rows
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("--- Original Dataset ---")
print(df)

# Remove duplicates
df = df.drop_duplicates()

# Fill missing values
df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculate total sales using Series
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\n--- Cleaned Dataset ---")
print(df)

# Filtering using loc
print("\nNorth Region:")
print(df.loc[df["Region"] == "North"])

# Filtering using iloc
print("\nFirst Five Records:")
print(df.iloc[0:5])

# Group by Region
print("\nRegion-wise Sales:")
print(df.groupby("Region")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Group by Category
print("\nCategory-wise Sales:")
print(df.groupby("Category")["Total_Sales"].agg(
    ["sum", "mean", "count"]
))

# Statistical description
print("\nStatistical Summary:")
print(df.describe())
#_______________________________________________________________________________________________________________
#Q5.2 – Multi-Chart Student Performance Report
import pandas as pd
import matplotlib.pyplot as plt

# Student dataset
data = {

    "Name": [
        "A", "B", "C", "D", "E",
        "F", "G", "H", "I", "J",
        "K", "L", "M", "N", "O",
        "P", "Q", "R", "S", "T"
    ],

    "Python": [
        80, 70, 90, 60, 85,
        75, 65, 95, 55, 88,
        78, 82, 68, 92, 73,
        86, 59, 77, 84, 91
    ],

    "Math": [
        75, 65, 85, 55, 80,
        70, 60, 90, 50, 83,
        73, 78, 63, 87, 68,
        81, 54, 72, 79, 86
    ],

    "English": [
        85, 75, 80, 65, 90,
        80, 70, 95, 60, 88,
        82, 85, 73, 92, 78,
        89, 62, 81, 86, 94
    ],

    "Science": [
        78, 68, 88, 58, 82,
        73, 63, 92, 53, 85,
        76, 80, 66, 89, 71,
        84, 56, 75, 82, 90
    ],

    "Computer": [
        90, 80, 95, 70, 88,
        82, 75, 98, 65, 92,
        85, 89, 78, 96, 81,
        91, 67, 84, 90, 97
    ]
}

df = pd.DataFrame(data)

subjects = [
    "Python", "Math", "English", "Science", "Computer"
]

# Subject averages
averages = df[subjects].mean()

print("Subject Averages:")
print(averages)

# Total marks
df["Total"] = df[subjects].sum(axis=1)

# Percentage
df["Percentage"] = df["Total"] / 5

# Grade calculation
def grade(p):

    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    else:
        return "F"


df["Grade"] = df["Percentage"].apply(grade)

print("\nStudent Report:")
print(df)

# Grade distribution
grade_count = df["Grade"].value_counts()

# Chart 1: Bar Chart
plt.figure(figsize=(8, 5))

bars = plt.bar(subjects, averages)

plt.bar_label(bars)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

plt.grid(axis="y")

plt.savefig("bar_chart.png", dpi=300)
plt.show()


# Chart 2: Pie Chart
plt.figure(figsize=(7, 7))

explode = [0.1] + [0] * (len(grade_count) - 1)

plt.pie(
    grade_count,
    labels=grade_count.index,
    autopct="%1.1f%%",
    explode=explode
)

plt.title("Grade Distribution")

plt.savefig("pie_chart.png", dpi=300)
plt.show()


# Chart 3: Histogram
plt.figure(figsize=(8, 5))

plt.hist(df["Percentage"], bins=5, edgecolor="black")

plt.title("Student Percentage Distribution")
plt.xlabel("Percentage")
plt.ylabel("Number of Students")

plt.grid()

plt.savefig("histogram.png", dpi=300)
plt.show()

print("\nAll Charts Saved Successfully!")

#END