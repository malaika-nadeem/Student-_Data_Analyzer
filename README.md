# Student Data Analyzer

**Student Data Analyzer** is a Python program that helps you manage, analyze, and visualize student data. You can enter multiple students’ information, calculate totals, averages, grades, and see a bar chart of total marks.

## Features

* Add multiple students with their names, roll numbers, subjects, and marks.
* Automatically calculate:

  * Total marks
  * Average marks
  * Maximum and minimum marks
  * Grade (A, B, C, D, F)
* Display a detailed report of each student.
* Visualize student performance with a bar chart of total marks.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/malaika-nadeem/Student-Data-Analyzer.git
   ```
2. Navigate to the project directory:

   ```bash
   cd student-data-analyzer
   ```
3. Install the required Python libraries:

   ```bash
   pip install numpy matplotlib
   ```

## Usage

1. Run the program:

   ```bash
   python student_data_analyzer.py
   ```
2. Follow the prompts to enter student details. Type `exit` anytime to stop adding students.
3. Once finished, the program will display a report for all students and show a bar chart of total marks.

## Example

```text
Enter student name: Malaika
Enter roll number: 01
Enter subjects (comma separated): Math, Physics, English
Enter marks (comma separated): 95, 88, 92
Data entered successfully.

Enter student name: exit
```

**Output:**

* Detailed report for each student
* Bar chart showing total marks

