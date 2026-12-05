
import json
import os
from datetime import datetime, date
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "capsules.json")

FILE_NAME = "capsules.json"
DATE_FORMAT = "%d-%m-%Y"


class Capsule:

    def __init__(self, title, message, unlock_date):
        self.title = title
        self.message = message
        self.unlock_date = unlock_date

    def get_status(self):
        if date.today() >= self.unlock_date:
            return "Ready"
        return "Locked"

    def days_remaining(self):
        return (self.unlock_date - date.today()).days

    def to_dict(self):
        return {
            "title": self.title,
            "message": self.message,
            "unlock_date": self.unlock_date.strftime(DATE_FORMAT)
        }

    @staticmethod
    def from_dict(data):
        unlock_date = datetime.strptime(
            data["unlock_date"], DATE_FORMAT
        ).date()

        return Capsule(
            data["title"],
            data["message"],
            unlock_date
        )


class TimeCapsuleApp:

    def __init__(self):
        self.capsules = []
        self.load_capsules()

    # Load capsules from JSON file
    def load_capsules(self):
        try:
            with open(FILE_NAME, "r") as file:
                data = json.load(file)

            self.capsules = [
                Capsule.from_dict(item) for item in data
            ]

            print("Previous capsules loaded successfully!")

        except FileNotFoundError:
            print("No previous capsules found. Starting fresh.")

        except (json.JSONDecodeError, KeyError, ValueError, TypeError):
            print("Capsule file is invalid or corrupted. Starting fresh.")
            self.capsules = []

    # Save capsules to JSON file
    def save_capsules(self):
        try:
            with open(FILE_NAME, "w", encoding="utf-8") as file:
                json.dump(
                    [capsule.to_dict() for capsule in self.capsules],
                    file,
                    indent=4
                )
            print("Capsules saved successfully!")
        except Exception as e:
            print("Error saving capsules:", e)

    # Create a new capsule
    def create_capsule(self):
        title = input("Enter title: ").strip()

        if not title:
            print("Title cannot be empty.")
            return

        for capsule in self.capsules:
            if capsule.title.casefold() == title.casefold():
                print("A capsule with this title already exists.")
                return

        message = input("Enter message: ").strip()

        if not message:
            print("Message cannot be empty.")
            return

        try:
            date_input = input(
                "Enter unlock date (DD-MM-YYYY): "
            )

            unlock_date = datetime.strptime(
                date_input, DATE_FORMAT
            ).date()

            if unlock_date < date.today():
                print("Past dates are not allowed.")
                return

        except ValueError:
            print("Invalid date! Use DD-MM-YYYY format.")
            return

        capsule = Capsule(title, message, unlock_date)

        self.capsules.append(capsule)

        self.save_capsules()
        print("Capsule sealed successfully!")

    # View all capsules
    def view_capsules(self):
        if not self.capsules:
            print("No capsules available.")
            return

        print("\n========== ALL CAPSULES ==========")

        for index, capsule in enumerate(self.capsules, start=1):
            status = capsule.get_status()

            print(f"\n{index}. Title: {capsule.title}")
            print(
                "   Unlock Date:",
                capsule.unlock_date.strftime(DATE_FORMAT)
            )
            print("   Status:", status)

        print("\n==================================")

    # Open a capsule
    def open_capsule(self):
        if not self.capsules:
            print("No capsules available.")
            return

        title = input("Enter title: ").strip()

        for capsule in self.capsules:

            if capsule.title.casefold() == title.casefold():

                if capsule.get_status() == "Ready":
                    print("\n========== YOUR TIME CAPSULE ==========")
                    print("Title:", capsule.title)
                    print("Message:", capsule.message)
                    print("=======================================")

                else:
                    days = capsule.days_remaining()

                    print(
                        f"This capsule is locked. "
                        f"Come back in {days} days."
                    )

                return

        print("Capsule not found.")

    # Find the next capsule to unlock
    def next_capsule(self):
        locked_capsules = [
            capsule for capsule in self.capsules
            if capsule.get_status() == "Locked"
        ]

        if not locked_capsules:
            print("There are no locked capsules.")
            return

        next_one = min(
            locked_capsules,
            key=lambda capsule: capsule.unlock_date
        )

        print("\n========== NEXT CAPSULE ==========")
        print("Title:", next_one.title)
        print(
            "Unlock Date:",
            next_one.unlock_date.strftime(DATE_FORMAT)
        )
        print("Days Remaining:", next_one.days_remaining())
        print("==================================")

    # Main menu
    def menu(self):
        while True:

            print("\n========== TIME CAPSULE ==========")
            print("1. Create a capsule")
            print("2. View all capsules")
            print("3. Open a capsule")
            print("4. Next capsule to unlock")
            print("5. Exit")
            print("=================================")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.create_capsule()

            elif choice == "2":
                self.view_capsules()

            elif choice == "3":
                self.open_capsule()

            elif choice == "4":
                self.next_capsule()

            elif choice == "5":
                self.save_capsules()
                print("Your memories are safely stored. Goodbye!")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    app = TimeCapsuleApp()
    app.menu()
