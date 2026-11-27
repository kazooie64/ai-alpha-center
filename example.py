"""Illustrate simple returns using made-up prices."""


def main():
    prices = (100, 105, 98, 101)
    print("Simple returns using synthetic prices:")
    for previous, current in zip(prices, prices[1:]):
        simple_return = current / previous - 1
        print(f"{previous:>3} -> {current:>3}: {simple_return:+.2%}")


if __name__ == "__main__":
    main()
