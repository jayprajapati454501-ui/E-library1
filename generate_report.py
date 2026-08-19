from collections import Counter
from datetime import datetime
import csv

class Library:
    def __init__(self):
        self.data = []

    def load_data(self, file_path):
        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            self.data = list(reader)

    def calculate_statistics(self):
        if not self.data:
            return {}

        # Most borrowed book
        book_count = Counter(
            record["Book_ID"] for record in self.data
            if record.get("Book_ID")
        )

        most_borrowed = book_count.most_common(1)[0]

        # Average borrowing time
        borrowing_times = []

        for record in self.data:
            issue = record.get("Issue_Date")
            return_date = record.get("Return_Date")

            if issue and return_date:
                issue_date = datetime.strptime(issue, "%Y-%m-%d")
                returned = datetime.strptime(return_date, "%Y-%m-%d")

                days = (returned - issue_date).days
                borrowing_times.append(days)

        average_time = (
            sum(borrowing_times) / len(borrowing_times)
            if borrowing_times else 0
        )

        # Busiest day
        issue_days = []

        for record in self.data:
            if record.get("Issue_Date"):
                date = datetime.strptime(
                    record["Issue_Date"], "%Y-%m-%d"
                )
                issue_days.append(date.strftime("%A"))

        busiest_day = (
            Counter(issue_days).most_common(1)[0]
            if issue_days else ("N/A", 0)
        )

        return {
            "total_transactions": len(self.data),
            "most_borrowed_book": most_borrowed[0],
            "borrow_count": most_borrowed[1],
            "average_borrowing_time": round(average_time, 2),
            "busiest_day": busiest_day[0],
            "busiest_day_transactions": busiest_day[1]
        }

    def generate_report(self):
        statistics = self.calculate_statistics()

        if not statistics:
            print("No data available for report.")
            return

        print("\n================================")
        print("       E-LIBRARY REPORT")
        print("================================")

        print("Total Transactions:",
              statistics["total_transactions"])

        print("Most Borrowed Book:",
              statistics["most_borrowed_book"])

        print("Number of Borrowings:",
              statistics["borrow_count"])

        print("Average Borrowing Time:",
              statistics["average_borrowing_time"], "days")

        print("Busiest Day:",
              statistics["busiest_day"])

        print("Transactions on Busiest Day:",
              statistics["busiest_day_transactions"])

        print("================================")
        print("Report generated successfully!")


# Create object
library = Library()

# Load CSV data
library.load_data("library_transactions.csv")

# Generate summary report
library.generate_report()