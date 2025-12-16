try:
    N = int(input("Enter an integer N: "))
except ValueError:
    print("Invalid input. Please enter a valid integer.")
    exit()
odd_numbers = [x for x in range(N) if x % 2 != 0]

print(f"List of odd numbers less than {N}: {odd_numbers}")

fruits = ["apple", "banana", "orange", "grape", "kiwi"]

cf = [fruit.capitalize() for fruit in fruits]
print(f"\nOriginal list: {fruits}")
print(f"List with capitalized first letters: {cf}")