def test_division():
    try:
        ressult=10/0
    except ZeroDivisionError:
        print("Division by zero is not allowed.")
    else:
        print("Test Failed:Exception not raised.")
    finally:
        print("Test Completed.")
test_division()