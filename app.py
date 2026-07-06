from services.market import MarketService


def main():

    data = MarketService.get_market()

    print("=" * 40)
    print("🚀 AlphaPulse Daily")
    print("=" * 40)

    mapping = {
        "bitcoin": "BTC",
        "ethereum": "ETH",
        "solana": "SOL"
    }

    for coin, symbol in mapping.items():

        price = data[coin]["usd"]

        change = data[coin]["usd_24h_change"]

        print(f"{symbol}")
        print(f"Price : ${price:,.2f}")
        print(f"24H   : {change:.2f}%")
        print()


if __name__ == "__main__":
    main()