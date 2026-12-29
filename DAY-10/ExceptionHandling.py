#Exception Handling Mechanisms:try,catch,finally,except,raise,assert
#in-built exceptions:ZeroDivisionError,ValueError,TypeError,IndexError,KeyError,FileNotFoundError
#AttributeError,ImportError,ModuleNotFoundError,NameError,StopIteration,KeyboardInterrupt
#try:
#    age=int(input("Enter  Age: "))
#    print("Student Age is: ",age)
#except ValueError:
#    print("Invalid input. Please enter a valid age.")
#except Exception as e:
#    print("An error occurred:", e)
#   print("Execution completed.")
#Sample data
#tc1:20,tc2:ten(invalid)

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