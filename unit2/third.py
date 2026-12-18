# Name: Anuj Kumar Singh
# ERP:RU-25-10250
# Unit: 2
# Question Number: 2.3
# Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def calculate():
    print("\n1.Add  2.Subtract  3.Multiply  4.Divide  5.Power")
    print("6.Square root  7.Logarithm  8.Sin  9.Cos  10.Tan")
    choice = input("Choose operation: ").strip()

    try:
        if choice in {"1", "2", "3", "4", "5"}:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            if choice == "1":
                result, expression = a + b, f"{a} + {b}"
            elif choice == "2":
                result, expression = a - b, f"{a} - {b}"
            elif choice == "3":
                result, expression = a * b, f"{a} * {b}"
            elif choice == "4":
                result, expression = a / b, f"{a} / {b}"
            else:
                result, expression = a ** b, f"{a} ** {b}"
        elif choice in {"6", "7", "8", "9", "10"}:
            a = float(input("Enter number (angle in degrees for trig): "))
            if choice == "6":
                if a < 0:
                    raise NegativeSqrtError("Cannot calculate real square root of a negative number.")
                result, expression = math.sqrt(a), f"sqrt({a})"
            elif choice == "7":
                result, expression = math.log(a), f"log({a})"
            elif choice == "8":
                result, expression = math.sin(math.radians(a)), f"sin({a})"
            elif choice == "9":
                result, expression = math.cos(math.radians(a)), f"cos({a})"
            else:
                result, expression = math.tan(math.radians(a)), f"tan({a})"
        else:
            print("Invalid operation.")
            return

        if not math.isfinite(result):
            raise OverflowError("Result is too large or not finite.")
    except ValueError as error:
        print("Value error:", error)
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except OverflowError as error:
        print("Overflow error:", error)
    except NegativeSqrtError as error:
        print("Custom error:", error)
    except TypeError as error:
        print("Type error:", error)
    else:
        print("Result:", result)
        history.append({"expression": expression, "result": result})
    finally:
        print("Audit status: calculation attempt completed.")


while True:
    calculate()
    again = input("\nDo you want another calculation? (y/n): ").lower()
    if again != "y":
        break

print("\n--- VALID CALCULATION HISTORY ---")
for item in history:
    print(item["expression"], "=", item["result"])
print("Valid calculations:", len(history))
