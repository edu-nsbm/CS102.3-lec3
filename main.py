def find_interest() -> None:
    rate: float = 10.0

    capital: float = float(input("Enter your investment: "))

    interest: float = capital * rate / 100
    print(f"Interest for 1 yr is: {interest}")


def find_interest_2() -> None:
    capital: float = float(input("Enter your investment: "))
    rate: float = float(input("Enter interest rate: "))
    yrs: int = int(input("Enter no of years: "))

    interest: float = capital * rate / 100 * yrs

    print(f"Interest is: {interest}")


def main() -> None:
    find_interest_2()


if __name__ == "__main__":
    main()
