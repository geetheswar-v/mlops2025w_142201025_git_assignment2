from utils import num_input, single_integer_input

def add(numbers: list[float]) -> float:
    return sum(numbers)

def main() -> None:
    print("Welcome to the Addition calculator!")
    n = single_integer_input("How many numbers do you want to add?", 2)
    numbers = num_input(n, "Enter a number")
    result = add(numbers)
    print(f"The Addition is: {result}")

if __name__ == "__main__":
    main()