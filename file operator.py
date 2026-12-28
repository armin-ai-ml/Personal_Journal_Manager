import os
from datetime import datetime


class JournalManager:
    def __init__(self, filename="journal.txt"):
        self.filename = filename

    # Add Entry
    def add_entry(self):
        entry = input("\nEnter your journal entry: ")

        try:
            with open(self.filename, "a") as file:
                timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                file.write(f"[{timestamp}]\n")
                file.write(entry + "\n")
                file.write("-" * 40 + "\n")

            print("\nEntry added successfully!")

        except PermissionError:
            print("Error: Permission denied.")

    # View Entries
    def view_entries(self):
        try:
            with open(self.filename, "r") as file:
                print("\nYour Journal Entries:")
                print("=" * 40)
                print(file.read())

        except FileNotFoundError:
            print("\nNo journal entries found. Start by adding one.")

    # Search Entry
    def search_entry(self):
        keyword = input("\nEnter keyword or date to search: ")

        try:
            with open(self.filename, "r") as file:
                content = file.read()

            if keyword.lower() in content.lower():
                print("\nMatching Entries:")
                print("=" * 40)

                entries = content.split("----------------------------------------")

                found = False

                for entry in entries:
                    if keyword.lower() in entry.lower():
                        print(entry.strip())
                        print("----------------------------------------")
                        found = True

                if not found:
                    print("No matching entries found.")

            else:
                print("No entries found for the keyword:", keyword)

        except FileNotFoundError:
            print("Error: The journal file does not exist.")

    # Delete Entries
    def delete_entries(self):
        if os.path.exists(self.filename):
            choice = input("Are you sure you want to delete all entries? (yes/no): ")

            if choice.lower() == "yes":
                os.remove(self.filename)
                print("All journal entries have been deleted.")
            else:
                print("Deletion cancelled.")
        else:
            print("No journal entries to delete.")

    # Menu
    def menu(self):
        while True:
            print("\n========== Personal Journal Manager ==========")
            print("1. Add a New Entry")
            print("2. View All Entries")
            print("3. Search for an Entry")
            print("4. Delete All Entries")
            print("5. Exit")

            choice = input("\nEnter your choice: ")

            if choice == "1":
                self.add_entry()

            elif choice == "2":
                self.view_entries()

            elif choice == "3":
                self.search_entry()

            elif choice == "4":
                self.delete_entries()

            elif choice == "5":
                print("\nThank you for using Personal Journal Manager!")
                break

            else:
                print("\nInvalid option. Please select a valid option.")


journal = JournalManager()
journal.menu()

