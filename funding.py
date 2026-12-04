"""A standalone funding example with illustrative quarterly balances."""
from decimal import Decimal


def dollars(thousands):
    return None if thousands is None else Decimal(thousands) * 1000


def loan_deposit_pct(loans, deposits):
    if loans is None or deposits is None or deposits == 0:
        return None
    return 100 * loans / deposits


def main():
    previous = None
    for period, loans, deposits in [
        ("June 30", 800_000, 1_000_000),
        ("September 30", 840_000, 1_100_000),
    ]:
        ratio = loan_deposit_pct(dollars(loans), dollars(deposits))
        print(f"{period}: {ratio:.2f}% (illustrative)")
        if previous is not None:
            print(f"Quarterly change: {ratio - previous:+.2f} percentage points")
        previous = ratio


if __name__ == "__main__":
    main()
