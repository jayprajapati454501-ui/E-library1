import csv

class Library:
    def __init__(self):
        self.data = []

    def load_data(self, file_path):
        """Load library transaction data from a CSV file."""
        try:
            with open(file_path, "r", newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                self.data = list(reader)

            print("Data loaded successfully!")
            print("Total records:", len(self.data))

        except FileNotFoundError:
            print("File not found:", file_path)

        except Exception as e:
            print("Error loading data:", e)



library = Library()


library.load_data("library_transactions.csv")

for record in library.data:
    print(record)