#Test Login API
#Rules:
#1.username can't be empty.
#2.password can't be empty.
#3.username must be admin
#4.password must be admin@123

#tescase design:
#TC001|admin|admin@123|login successful
#TC002|admin|admin@12|Incorrect Password
#TC003||admin@123|Empty Username
#TC004|admin||Empty Password
#TC005|user|admin@123|Invalid Username

def login(username, password):

    try:
        if username == "":
            raise ValueError("Empty Username")

        if password == "":
            raise ValueError("Empty Password")

        if username != "admin":
            raise ValueError("Invalid Username")

        if password != "admin@123":
            raise ValueError("Incorrect Password")

        return "Login Successful"

    except ValueError as e:
        return str(e)


# Test Cases
test_cases = [
    ("TC001", "admin", "admin@123", "Login Successful"),
    ("TC002", "admin", "admin@12", "Incorrect Password"),
    ("TC003", "", "admin@123", "Empty Username"),
    ("TC004", "admin", "", "Empty Password"),
    ("TC005", "user", "admin@123", "Invalid Username")
]


# Test Execution
for tc_id, username, password, expected in test_cases:

    try:
        actual = login(username, password)

        if actual == expected:
            print(tc_id, "PASS")
        else:
            print(tc_id, "FAIL")

    except Exception as e:
        print(tc_id, "ERROR:", e)