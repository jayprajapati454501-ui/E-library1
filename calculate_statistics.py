from collections import Counter
from datetime import datetime

class Library:
    def __init__(self):
        self.data = []

    def load_data(self, file_path):
        import csv

        with open(file_path, "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            self.data = list(reader)

    def calculate_statistics(self):
        if not self.data:
            print("No data available.")
            return

        
        book_count = Counter(
            record["Book_ID"] for record in self.data
            if record.get("Book_ID")
        )

        most_borrowed = book_count.most_common(1)[0]

        # 2. Average borrowing time
        borrowing_times = []

        for record in self.data:
            issue = record.get("Issue_Date")
            return_date = record.get("Return_Date")

            if issue and return_date:
                issue_date = datetime.strptime(issue, "%Y-%m-%d")
                return_date = datetime.strptime(return_date, "%Y-%m-%d")

                days = (return_date - issue_date).days
                borrowing_times.append(days)

        if borrowing_times:
            average_time = sum(borrowing_times) / len(borrowing_times)
        else:
            average_time = 0

        
        issue_days = []

        for record in self.data:
            issue = record.get("Issue_Date")

            if issue:
                date = datetime.strptime(issue, "%Y-%m-%d")
                issue_days.append(date.strftime("%A"))

        if issue_days:
            busiest_day = Counter(issue_days).most_common(1)[0]
        else:
            busiest_day = ("N/A", 0)

        # Display results
        print("\n--- Library Statistics ---")
        print("Most Borrowed Book:", most_borrowed[0])
        print("Number of Borrowings:", most_borrowed[1])
        print("Average Borrowing Time:", round(average_time, 2), "days")
        print("Busiest Day:", busiest_day[0])
        print("Transactions on Busiest Day:", busiest_day[1])



library = Library()

library.load_data("library_transactions.csv")
library.calculate_statistics()