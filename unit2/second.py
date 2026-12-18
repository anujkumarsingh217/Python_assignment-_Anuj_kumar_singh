# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 2
# Question Number: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0  # Global scope variable


def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def recursive_binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return recursive_binary_search(values, target, low, mid - 1)
    return recursive_binary_search(values, target, mid + 1, high)


def greet(name="Student"):
    return f"Hello, {name}!"


def show_details(name, course):
    return f"Name: {name}, Course: {course}"


def track_operation():
    global operation_count
    operation_count += 1
    return operation_count


def transform_pipeline(numbers, discount=10):
    cleaned = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return cleaned, evens, discounted, squared


while True:
    print("\n--- FUNCTIONAL & RECURSIVE TOOLKIT ---")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive list sum")
    print("4. Recursive binary search")
    print("5. Function arguments and scope")
    print("6. Data transformation pipeline")
    print("0. Exit")
    choice = input("Enter choice: ").strip()

    try:
        if choice == "1":
            n = int(input("Enter n (0 or more): "))
            if n < 0:
                print("Enter a non-negative number.")
                continue
            print("Fibonacci:", [fibonacci(i) for i in range(n)])
            track_operation()
        elif choice == "2":
            n = int(input("Enter a non-negative integer: "))
            if n < 0:
                print("Invalid input.")
                continue
            print("Factorial:", factorial(n))
            track_operation()
        elif choice == "3":
            values = list(map(int, input("Enter integers separated by spaces: ").split()))
            print("Recursive sum:", recursive_sum(values))
            track_operation()
        elif choice == "4":
            values = sorted(map(int, input("Enter integers separated by spaces: ").split()))
            target = int(input("Enter value to search: "))
            print("Sorted list:", values)
            print("Index:", recursive_binary_search(values, target))
            track_operation()
        elif choice == "5":
            name = input("Enter name (blank for default): ").strip()
            print(greet(name) if name else greet())
            course = input("Enter course: ")
            print(show_details(name or "Student", course))  # keyword arguments can also be used
            print("Operations executed:", track_operation())
        elif choice == "6":
            numbers = list(map(float, input("Enter numbers separated by spaces: ").split()))
            discount = float(input("Enter discount percentage (0-100): "))
            if not 0 <= discount <= 100:
                print("Discount must be between 0 and 100.")
                continue
            cleaned, evens, discounted, squared = transform_pipeline(numbers, discount)
            print("After removing negatives:", cleaned)
            print("Even values:", evens)
            print("Discounted even values:", discounted)
            print("Squared even values:", squared)
            track_operation()
        elif choice == "0":
            print("Total operations executed:", operation_count)
            break
        else:
            print("Invalid choice. Try again.")
    except ValueError:
        print("Invalid input. Please enter the correct data type.")
