# 📚 E-Library Data Insights Dashboard

A Python-based **E-Library Data Insights Dashboard** for analyzing library transaction data from CSV files. The project combines **Object-Oriented Programming (OOP)**, **CSV data processing**, **Pandas**, **Streamlit**, and **Plotly** to provide both statistical analysis and an interactive dashboard.

The dashboard helps analyze library transactions, books, members, categories, issue/return status, borrowing activity, and fines through interactive filters and visualizations.

---

## 🚀 Project Overview

The **E-Library Data Insights Dashboard** is designed to turn raw library transaction data into useful insights.

It provides:

* 📊 Interactive library dashboard
* 📚 Book borrowing analysis
* 👥 Member activity analysis
* 🗂️ Category-based filtering
* 📕 Issued and returned book statistics
* 💰 Fine analysis
* 📅 Monthly transaction trends
* 🏆 Most borrowed book identification
* ⏱️ Average borrowing time calculation
* 📈 Busiest-day analysis
* 📥 Filtered CSV data download
* 📋 Complete transaction data display

---

## ✨ Features

### 📊 Interactive Dashboard

The Streamlit dashboard displays important library metrics such as:

* Total transactions
* Total books
* Total members
* Issued books
* Total fines

The dashboard also allows users to filter the data by **Category** and **Status**.

### 📚 Most Borrowed Books

The project identifies the most frequently borrowed book using transaction counts. The dashboard also displays the **Top 10 Most Borrowed Books**.

### ⏱️ Average Borrowing Time

The system calculates the number of days between `Issue_Date` and `Return_Date` and determines the average borrowing duration.

### 📅 Busiest Day

Issue dates are converted into weekdays to determine which day has the highest number of library transactions.

### 💰 Fine Analysis

The dashboard calculates total fines and provides a category-wise visualization of fine collection.

### 📈 Transaction Trends

Monthly library transactions are calculated and displayed using an interactive Plotly line chart.

### 👥 Member Activity

The dashboard analyzes member activity using transaction counts and total fines for each member.

### 📥 Download Filtered Data

Users can download the currently filtered library transaction data as a CSV file directly from the dashboard.

---

## 🛠️ Technologies Used

| Technology   | Purpose                                   |
| ------------ | ----------------------------------------- |
| 🐍 Python    | Core programming language                 |
| 📊 Pandas    | Data processing and analysis              |
| 🎨 Plotly    | Interactive data visualization            |
| 🌐 Streamlit | Web-based dashboard                       |
| 📄 CSV       | Library transaction data storage          |
| 🧱 OOP       | `Library` class and data-analysis methods |

---

## 📁 Project Structure

```text
E-Library-Data-Insights/
│
├── 📄 e-library system.py
├── 📄 import csv.py
├── 📄 calculate_statistics.py
├── 📄 generate_report.py
├── 📄 elibrary_data.csv
├── 📄 library_transactions.csv
├── 📄 requirements.txt
└── 📄 README.md
```

> **Note:** The uploaded Python files use two CSV filenames. The Streamlit dashboard expects `elibrary_data.csv`, while the standalone library-analysis scripts use `library_transactions.csv`. Keep the filename consistent with the script you are running.

---

## 📄 CSV Data

The application reads library transaction data using Python's CSV functionality and Pandas.

The data is expected to contain fields used by the project, including:

```text
Transaction_ID
Book_ID
Book_Title
Member_ID
Member_Name
Category
Issue_Date
Return_Date
Status
Fine
```

The dashboard converts `Issue_Date` and `Return_Date` into datetime values before analysis.

---

## 🧱 Object-Oriented Design

The project uses a `Library` class to manage library data and perform analysis.

### `Library`

The class initializes an empty data collection:

```python
class Library:
    def __init__(self):
        self.data = []
```

It includes methods such as:

```text
load_data()
calculate_statistics()
generate_report()
```

The class-based design keeps data loading and analysis organized.

---

## 📊 Statistical Analysis

The `calculate_statistics()` method calculates:

```text
Total Transactions
Most Borrowed Book
Number of Borrowings
Average Borrowing Time
Busiest Day
Transactions on Busiest Day
```

The generated statistics are returned as a dictionary in the report implementation.

Example output:

```text
================================
       E-LIBRARY REPORT
================================

Total Transactions: 100
Most Borrowed Book: B001
Number of Borrowings: 15
Average Borrowing Time: 8.42 days
Busiest Day: Monday
Transactions on Busiest Day: 22

================================
Report generated successfully!
```

*The values above are example values only and are not taken from an uploaded dataset.*

---

## 📈 Dashboard Visualizations

The Streamlit dashboard provides several visualizations:

### 1. Transactions by Category

A bar chart shows the number of transactions for each library category.

### 2. Book Issue Status

A donut/pie chart displays the distribution of book statuses.

### 3. Top 10 Most Borrowed Books

A horizontal bar chart displays the books with the highest number of issues.

### 4. Fine Collection by Category

A bar chart displays the total fine amount for each category.

### 5. Monthly Library Transactions

A line chart displays transaction activity over time.

## These visualizations are implemented using Plotly Express.

## 🔎 Dashboard Filters

The sidebar provides interactive filters for:

```text
Category
Status
```

Selecting a filter updates the dashboard calculations, charts, member activity table, and transaction data.

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/E-Library-Data-Insights.git
```

### 2. Open the Project

```bash
cd E-Library-Data-Insights
```

### 3. Create a Virtual Environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies

Create a `requirements.txt` file containing:

```text
streamlit
pandas
plotly
```

Then run:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Dashboard

Start the Streamlit application with:

```bash
streamlit run "e-library system.py"
```

After running the command, Streamlit will provide a local URL where the dashboard can be opened in a browser.

Make sure the CSV file expected by the dashboard is in the same project directory:

```text
elibrary_data.csv
```

The dashboard explicitly loads this filename.

---

## 🧮 Run Statistical Analysis

The standalone statistics program can be executed with:

```bash
python calculate_statistics.py
```

## It loads the library transaction CSV and calculates the most borrowed book, average borrowing time, and busiest day.

## 📄 Generate a Library Report

Run:

```bash
python generate_report.py
```

The report displays:

```text
Total Transactions
Most Borrowed Book
Number of Borrowings
Average Borrowing Time
Busiest Day
Transactions on Busiest Day
```

The report is generated from the statistics calculated by the `Library` class.

---

## 📥 Load CSV Data

The CSV loading functionality uses `csv.DictReader` to convert transaction records into Python dictionaries.

Example:

```python
library = Library()
library.load_data("library_transactions.csv")
```

The CSV loader also handles missing files and reports loading errors.

---

## 💡 Example Workflow

```text
CSV File
   │
   ▼
Load Library Data
   │
   ▼
Data Processing
   │
   ├── Calculate Statistics
   │
   ├── Analyze Books
   │
   ├── Analyze Members
   │
   ├── Analyze Categories
   │
   └── Analyze Fines
   │
   ▼
Interactive Dashboard
   │
   ├── Charts
   ├── Filters
   ├── Tables
   └── Download Filtered CSV
```

---

## 🎯 Project Objectives

The main objectives of this project are:

1. To read and process library transaction data from CSV files.
2. To apply Python programming concepts to real-world library data.
3. To use Object-Oriented Programming for organizing library analysis.
4. To calculate useful statistical metrics.
5. To visualize library activity through an interactive dashboard.
6. To identify borrowing patterns and popular books.
7. To analyze member activity and fines.
8. To provide filtered data for further analysis.

---

## 🌟 Key Learning Outcomes

This project demonstrates practical knowledge of:

* Python fundamentals
* Classes and objects
* File handling
* CSV processing
* Exception handling
* Lists and dictionaries
* `Counter` from the `collections` module
* Date and time processing
* Pandas DataFrames
* Data aggregation
* Data filtering
* Data visualization
* Streamlit dashboard development
* Plotly charts
* Basic data analytics

---

## 🔮 Future Improvements

Possible future enhancements include:

* 🔐 User login and authentication
* 🗃️ Database integration using SQLite/MySQL
* 🔍 Advanced book search
* 👤 Member profile management
* 📧 Automated overdue notifications
* 📑 PDF report generation
* 📊 More advanced analytics
* 📱 Improved mobile dashboard layout
* 📤 Excel export functionality
* 📅 Date-range filtering
* 🔔 Overdue-book alerts

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature/new-feature
```

3. Make your changes.
4. Commit your changes.

```bash
git commit -m "Add new feature"
```

5. Push the branch.

```bash
git push origin feature/new-feature
```

6. Open a Pull Request.

---

## 🐛 Issues

If you find a bug or have an idea for improvement, create an issue in the GitHub repository with:

* A clear description of the problem
* Steps to reproduce it
* Expected behavior
* Actual behavior
* Relevant screenshots or error messages

---

## 📜 License

This project does not currently specify a license in the provided source files.

If you plan to make the repository public, consider adding an appropriate open-source license such as the MIT License.

---

## 👨‍💻 Author

**Your Name**

> Replace `Your Name` with your GitHub name before publishing the repository.

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub!

---

### 📚 E-Library Data Insights

**Built with Python 🐍 | Pandas 📊 | Streamlit 🌐 | Plotly 📈 | CSV 📄**
