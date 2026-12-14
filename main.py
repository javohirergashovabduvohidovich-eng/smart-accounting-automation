"""
Smart Accounting Automation
Intelligent Accounting and Financial Automation Platform
"""

from datetime import datetime


APP_NAME = "Smart Accounting Automation"
VERSION = "0.1.0"


def display_header():
    print("=" * 55)
    print(f"  {APP_NAME}")
    print(f"  Version: {VERSION}")
    print("=" * 55)


def display_menu():
    print("\nMAIN MENU")
    print("1. Accounting operations")
    print("2. Financial reports")
    print("3. Database management")
    print("4. Tax compliance")
    print("5. Exit")


def main():
    display_header()

    print(f"System started: {datetime.now():%Y-%m-%d %H:%M:%S}")

    while True:
        display_menu()

        choice = input("\nSelect an option: ").strip()

        if choice == "1":
            print("Accounting module is under development.")

        elif choice == "2":
            print("Financial reporting module is under development.")

        elif choice == "3":
            print("Database module is under development.")

        elif choice == "4":
            print("Tax compliance module is under development.")

        elif choice == "5":
            print("\nThank you for using Smart Accounting Automation!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
