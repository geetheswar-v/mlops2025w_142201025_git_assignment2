def add(a: float, b: float) -> float:
    return a + b

def main() -> None:
    print("Welcome to the Addition calculator!")
    result = add(10, 20)
    print(f"The Addition is: {result}")

if __name__ == "__main__":
    main()