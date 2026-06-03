
import csv
import os
from datetime import datetime

# ── Hardcoded stock price dictionary (USD) ───────────────
STOCK_PRICES = {
    "AAPL":  189.50,   # Apple Inc.
    "TSLA":  248.75,   # Tesla Inc.
    "GOOGL": 175.30,   # Alphabet Inc.
    "MSFT":  415.20,   # Microsoft Corp.
    "AMZN":  185.60,   # Amazon.com Inc.
    "NFLX":  628.40,   # Netflix Inc.
    "META":  502.10,   # Meta Platforms Inc.
    "NVDA":  875.90,   # NVIDIA Corp.
    "RELIANCE": 2950.00,  # Reliance Industries (INR-equiv demo)
    "TCS":   3800.00,  # Tata Consultancy Services
}


def display_banner():
    """Print a welcome banner."""
    print("\n" + "=" * 60)
    print("       STOCK PORTFOLIO TRACKER -- CodeAlpha")
    print("=" * 60)
    print("  Track your stock investments and calculate total value.")
    print("=" * 60)


def display_available_stocks():
    """Show all supported tickers and their current prices."""
    print("\n  Available Stocks (Hardcoded Prices):")
    print("  " + "-" * 44)
    print(f"  {'Ticker':<10} {'Company / Description':<26} {'Price (USD)'}")
    print("  " + "-" * 44)

    descriptions = {
        "AAPL": "Apple Inc.",
        "TSLA": "Tesla Inc.",
        "GOOGL": "Alphabet Inc.",
        "MSFT": "Microsoft Corp.",
        "AMZN": "Amazon.com Inc.",
        "NFLX": "Netflix Inc.",
        "META": "Meta Platforms Inc.",
        "NVDA": "NVIDIA Corp.",
        "RELIANCE": "Reliance Industries",
        "TCS": "Tata Consultancy Services",
    }

    for ticker, price in STOCK_PRICES.items():
        print(f"  {ticker:<10} {descriptions[ticker]:<26} ${price:,.2f}")
    print("  " + "-" * 44 + "\n")


def get_stock_input() -> dict:
    """
    Interactively collect stock names and quantities from the user.
    Returns a dict like {'AAPL': 5, 'TSLA': 2}.
    """
    portfolio = {}
    print("  Enter your stock holdings (type 'done' when finished).\n")

    while True:
        ticker = input("  Stock ticker (e.g. AAPL): ").strip().upper()

        if ticker.lower() == "done":
            if not portfolio:
                print("  No stocks entered yet. Please add at least one.\n")
                continue
            break

        if ticker not in STOCK_PRICES:
            print(f"  '{ticker}' not found. Choose from the list above.\n")
            continue

        if ticker in portfolio:
            print(f"  '{ticker}' already added. Update quantity? (yes/no)")
            choice = input("  > ").strip().lower()
            if choice not in ("yes", "y"):
                continue

        while True:
            qty_str = input(f"  Quantity for {ticker}: ").strip()
            try:
                qty = float(qty_str)
                if qty <= 0:
                    print("  Quantity must be a positive number.")
                    continue
                break
            except ValueError:
                print("  Please enter a valid number.")

        portfolio[ticker] = qty
        price = STOCK_PRICES[ticker]
        value = price * qty
        print(f"  Added: {qty} x {ticker} @ ${price:,.2f} = ${value:,.2f}\n")

    return portfolio


def calculate_portfolio(portfolio: dict) -> tuple:
    """
    Calculate per-stock values and total portfolio worth.
    Returns (breakdown list, total value).
    """
    breakdown = []
    total = 0.0

    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        value = price * qty
        total += value
        breakdown.append({
            "ticker": ticker,
            "quantity": qty,
            "price": price,
            "value": value,
        })

    return breakdown, total


def display_portfolio_report(breakdown: list, total: float):
    """Print a formatted portfolio summary table."""
    print("\n" + "=" * 65)
    print("                  PORTFOLIO SUMMARY REPORT")
    print("=" * 65)
    print(f"  {'Stock':<8} {'Qty':>8} {'Price (USD)':>14} {'Value (USD)':>14}")
    print("  " + "-" * 50)

    for row in breakdown:
        print(f"  {row['ticker']:<8} {row['quantity']:>8.2f} "
              f"  ${row['price']:>12,.2f}  ${row['value']:>12,.2f}")

    print("  " + "-" * 50)
    print(f"  {'TOTAL':>32}:  ${total:>12,.2f}")
    print("=" * 65)

    # Percentage breakdown
    print("\n  Portfolio Allocation:")
    for row in breakdown:
        pct = (row["value"] / total) * 100 if total else 0
        bar = "#" * int(pct / 2)
        print(f"  {row['ticker']:<8} {bar:<25} {pct:.1f}%")
    print()


def save_to_csv(breakdown: list, total: float):
    """Save the portfolio report to a CSV file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"portfolio_report_{timestamp}.csv"
    filepath = os.path.join(os.path.dirname(__file__), filename)

    with open(filepath, "w", newline="") as csvfile:
        fieldnames = ["Ticker", "Quantity", "Price_USD", "Value_USD", "Allocation_%"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for row in breakdown:
            pct = (row["value"] / total) * 100 if total else 0
            writer.writerow({
                "Ticker":        row["ticker"],
                "Quantity":      row["quantity"],
                "Price_USD":     row["price"],
                "Value_USD":     round(row["value"], 2),
                "Allocation_%":  round(pct, 2),
            })
        # Summary row
        writer.writerow({
            "Ticker": "TOTAL", "Quantity": "", "Price_USD": "",
            "Value_USD": round(total, 2), "Allocation_%": 100.0,
        })

    print(f"  Report saved to: {filename}")


def save_to_txt(breakdown: list, total: float):
    """Save the portfolio report to a plain text file."""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"portfolio_report_{timestamp}.txt"
    filepath = os.path.join(os.path.dirname(__file__), filename)

    with open(filepath, "w") as f:
        f.write("STOCK PORTFOLIO REPORT — CodeAlpha\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 65 + "\n")
        f.write(f"{'Stock':<8} {'Qty':>8} {'Price (USD)':>14} {'Value (USD)':>14}\n")
        f.write("-" * 50 + "\n")
        for row in breakdown:
            f.write(f"{row['ticker']:<8} {row['quantity']:>8.2f} "
                    f"  ${row['price']:>12,.2f}  ${row['value']:>12,.2f}\n")
        f.write("-" * 50 + "\n")
        f.write(f"{'TOTAL':>32}:  ${total:>12,.2f}\n")

    print(f"  Report saved to: {filename}")


def main():
    """Entry point for the Stock Portfolio Tracker."""
    display_banner()
    display_available_stocks()

    portfolio = get_stock_input()
    breakdown, total = calculate_portfolio(portfolio)
    display_portfolio_report(breakdown, total)

    # Ask user to save
    print("  Save report? Enter: csv / txt / both / no")
    choice = input("  > ").strip().lower()

    if choice in ("csv", "both"):
        save_to_csv(breakdown, total)
    if choice in ("txt", "both"):
        save_to_txt(breakdown, total)

    print("\n  Thank you for using Stock Portfolio Tracker! -- CodeAlpha\n")


if __name__ == "__main__":
    main()
