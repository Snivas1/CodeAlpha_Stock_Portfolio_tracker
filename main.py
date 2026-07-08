from utils import print_title
from portfolio import (
    add_stock,
    view_portfolio,
    portfolio_summary,
    update_stock, remove_stock, save_portfolio
)
def show_menu():

    while True:

        print_title()

        print("\n1️⃣ Add Stock")
        print("2️⃣ View Portfolio")
        print("3️⃣ Update Stock")
        print("4️⃣ Remove Stock")
        print("5️⃣ Portfolio Summary")
        print("6️⃣ Save Portfolio")
        print("7️⃣ Exit")

        choice = input("\nChoose an option: ")

        if choice == "1":
            add_stock()

        elif choice == "2":
            view_portfolio()

        elif choice == "3":
            update_stock()

        elif choice == "4":
            remove_stock()

        elif choice == "5":
            portfolio_summary()

        elif choice == "6":
            save_portfolio()

        elif choice == "7":
            print("\n👋 Thank you for using the Portfolio Tracker.")
            break

        else:
            print("\n❌ Invalid option!")


if __name__ == "__main__":
    show_menu()