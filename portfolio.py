import json
from stock_data import get_stock_price
from utils import print_success, print_error, print_warning

# Store portfolio in memory
portfolio = []


def add_stock():
    """Add a stock to the portfolio."""

    symbol = input("\nEnter Stock Symbol: ").upper().strip()

    current_price = get_stock_price(symbol)

    if current_price is None:
        print_error("Stock symbol not found.")
        return

    try:
        quantity = int(input("Enter Quantity: "))

        if quantity <= 0:
            print_warning("Quantity must be greater than zero.")
            return

        buy_price = float(input("Enter Buying Price: "))

    except ValueError:
        print_error("Please enter valid numbers.")
        return

    stock = {
        "symbol": symbol,
        "quantity": quantity,
        "buy_price": buy_price,
        "current_price": current_price
    }

    portfolio.append(stock)

    print_success(f"{symbol} added successfully!")


def view_portfolio():
    """Display all stocks in the portfolio."""

    if not portfolio:
        print_warning("Portfolio is empty.")
        return

    print("\n" + "=" * 75)
    print("                    📊 YOUR PORTFOLIO")
    print("=" * 75)

    print(f"{'Symbol':<12}{'Quantity':<12}{'Buy Price':<15}{'Current Price'}")
    print("-" * 75)

    for stock in portfolio:
        print(
            f"{stock['symbol']:<12}"
            f"{stock['quantity']:<12}"
            f"${stock['buy_price']:<14.2f}"
            f"${stock['current_price']:.2f}"
        )

    print("=" * 75)


def portfolio_summary():
    """Display investment summary."""

    if not portfolio:
        print_warning("Portfolio is empty.")
        return

    total_investment = 0
    current_value = 0

    for stock in portfolio:
        investment = stock["quantity"] * stock["buy_price"]
        current = stock["quantity"] * stock["current_price"]

        total_investment += investment
        current_value += current

    profit = current_value - total_investment

    print("\n" + "=" * 55)
    print("             📊 PORTFOLIO SUMMARY")
    print("=" * 55)

    print(f"Total Investment : ${total_investment:.2f}")
    print(f"Current Value    : ${current_value:.2f}")

    if profit >= 0:
        print_success(f"Profit           : +${profit:.2f}")
    else:
        print_error(f"Loss             : -${abs(profit):.2f}")

    print("=" * 55)


def update_stock():
    """Update quantity and buying price of an existing stock."""

    if not portfolio:
        print_warning("Portfolio is empty.")
        return

    symbol = input("\nEnter Stock Symbol to update: ").upper().strip()

    for stock in portfolio:

        if stock["symbol"] == symbol:

            try:
                new_quantity = int(input("Enter New Quantity: "))

                if new_quantity <= 0:
                    print_warning("Quantity must be greater than zero.")
                    return

                new_buy_price = float(input("Enter New Buying Price: "))

            except ValueError:
                print_error("Please enter valid numbers.")
                return

            stock["quantity"] = new_quantity
            stock["buy_price"] = new_buy_price

            print_success(f"{symbol} updated successfully!")
            return

    print_error("Stock not found in portfolio.")


def remove_stock():
    """Remove a stock from the portfolio."""

    if not portfolio:
        print_warning("Portfolio is empty.")
        return

    symbol = input("\nEnter Stock Symbol to remove: ").upper().strip()

    for stock in portfolio:

        if stock["symbol"] == symbol:
            portfolio.remove(stock)
            print_success(f"{symbol} removed successfully!")
            return

    print_error("Stock not found in portfolio.")


def save_portfolio():
    """Save portfolio to JSON file."""

    try:
        with open("data/portfolio.json", "w") as file:
            json.dump(portfolio, file, indent=4)

        print_success("Portfolio saved successfully!")

    except Exception as e:
        print_error(f"Failed to save portfolio: {e}")
        