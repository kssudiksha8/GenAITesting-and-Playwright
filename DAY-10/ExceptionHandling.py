# Exception Handling in Python



try:
    a=int(input("Enter a number 1: "))
    b=int(input("Enter a number 2: "))
    c=a/b
    print("Result: ",c)
except ValueError:
    print("Please enter a valid integer for both numbers.")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
finally:
    print("Execution completed.")