SCENARIO:-- 
write test cases for updating product details in an E-Commerce application.


PROMPT:--
Role:
Act as a Software Tester with good knowledge of manual testing and software testing concepts.

Context:
I am working on an E-Commerce application where the admin can add, view, edit and delete products. Each product has details like name, price, description, quantity, category and image.

Task:
Write test cases for the Update Product Details feature to check whether the admin can update product information correctly.

Constraints:
1. Include both positive and negative test cases.
2. Cover boundary conditions and basic security testing.
3. Check whether mandatory fields are properly validated.
4. Test invalid values like negative price, negative quantity and empty fields.
5. Check whether a normal customer can access the update feature.
6. Avoid repeating similar test cases.
7. Keep the test steps simple and easy to understand.
8. Do not include rules that are not mentioned in the application details.

Output Format:
Present all test cases in a table with these columns:
- Test Case ID
- Test Scenario
- Preconditions
- Test Steps
- Test Data
- Expected Result
- Priority

Examples:

Example 1:
- Test Case ID: TC01
- Test Scenario: Update product name.
- Preconditions: Admin is logged in and a product already exists.
- Test Steps: Open the product page, select a product, change its name and click Update.
- Test Data: Samsung Galaxy S25.
- Expected Result: Product name should be updated successfully.
- Priority: High.

Example 2:
- Test Case ID: TC02
- Test Scenario: Enter negative product price.
- Preconditions: Admin is logged in and editing a product.
- Test Steps: Enter -500 in the price field and click Update.
- Test Data: -500.
- Expected Result: The system should display an error message and should not accept the negative price.
- Priority: High.

Generate at least 25 different test cases covering all the above scenarios.


------------------------------------------------------------------------------------------------------------


weak prompt --> strong prompt

1. Give test data
Weak: Give test data.
Strong: Act as a software tester and generate valid and invalid test data for an E-Commerce application in a table.

2. Find bugs in this text
Weak: Find bugs in this text.
Strong: Act as a tester and identify errors in the given text. List each bug with its description.

3. Summarise the bug
Weak: Summarise the bug.
Strong: Summarize the given bug in simple words, including its cause and impact.

4. Is this answer correct?
Weak: Is this answer correct?
Strong: Check the given answer for correctness, identify mistakes and provide the correct answer with a simple explanation.


------------------------------------------------------------------------------------------------------------

Practical Activity
Task: re-writing weak prompt

1. College Admission chatbot
weak prompt - Tell me about admission.
Task:
    -define Roles
    -provide college related information
    -define the suitable output format

improved prompt -
Act as a helpful College Admission Assistant. Provide students with information about college courses, eligibility, admission process, fees, required documents and important dates. Understand the student's question and give correct information in simple language. Do not provide wrong or unknown details. If you don't know an answer, ask the student to contact the college office. Present the answer with clear headings and short points.


2. Customer support Assistance
weak prompt - Help the customer with thier problem
Task:
    -define customer support role
    -specify the company's product or service cntext
    -define how to troubleshoot the customer problems
    -restrict unsupported solutions
    -define response structure and escalation rules

improved prompt -
Act as a friendly Customer Support Executive for an E-Commerce company. Help customers with problems related to orders, payments, returns, refunds and delivery. Understand their problem and provide simple step-by-step solutions. Give only correct and company-related information. Do not suggest solutions you are unsure about or ask for passwords and OTPs. If the problem cannot be solved, guide the customer to contact the support team. Keep your response polite, simple and clear.


------------------------------------------------------------------------------------------------------------

TASK:
generate test cases for login  and checkout pages in acdemacybugs.com 
use 6parts of prompt anatomy and make the prompt by updating the existing prompt and note the version

prompt -
Prompt Version: V2.2

Act as a Manual Software Test Engineer with 5 years of experience. Generate 20 test cases (10 Login and 10 Checkout) for AcademyBugs.com.
Include positive and negative scenarios such as valid/invalid login, empty fields, password masking, valid checkout, invalid details, and order placement.
Use simple English, realistic test data, clear steps, and expected results. Do not create duplicate test cases or assume unavailable features.
Present the test cases in a table with: TC_ID, Module, Test Scenario, Preconditions, Steps, Test Data, Expected Result, Actual Result, and Status. Set Actual Result and Status to Not Executed.

---------------------------------------------------------------------------------------------------------------------------------------------


AI-Generated Test Cases for https://academybugs.com
Act as a Senior QA Engineer at an E-commerce company. You have to generate 10 test cases for Login page and Cart page of https://academybugs.com. Use simple English, follow the test case template. The output should be in table format.

Response:
AcademyBugs – Login Page and Cart Page Test Cases
Role: Senior QA Engineer – E-commerce
Application: AcademyBugs
Testing Type: Functional Testing, Negative Testing, UI Testing, and Validation Testing.

I have referred to the AcademyBugs website and its practice scenarios to identify the available login and cart functionality. The website includes account sign-in fields, product listings, add-to-cart functionality, and a shopping cart.

Test Case Template:

Test Case ID | Requirements/Scenario | Title | Preconditions | Steps | Test Data | Expected Result | Actual Result

I have prepared 10 test cases for Login and 10 test cases for Cart (20 total).

Module 1: Login Page – 10 Test Cases
Module: User Login
Objective: Verify that users can log in successfully and that invalid login attempts are handled correctly.

+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| Test Case  | Scenario| Title                                | Preconditions                 | Test Steps                                       | Test Data                 | Expected Outcome                         | Actual Outcome   |
| ID         |         |                                      |                              |                                                  |                           |                                          |                  |
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_01  | Login   | Check login using correct credentials| Registered account exists   | Open login, enter email and password, click Sign In | Valid email and password | User should log in successfully.       | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_02  | Login   | Check login using unknown email      | Login page is open           | Enter unregistered email, enter password, click Sign In | newuser456@gmail.com | Login should be rejected with an error. | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_03  | Login   | Check login with incorrect password  | Registered account exists    | Enter registered email, enter wrong password, click Sign In | Wrong456@           | Invalid password message should appear. | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_04  | Login   | Check login with both fields empty   | Login page is open           | Leave both fields empty and click Sign In        | Blank email and password | Required-field messages should appear.  | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_05  | Login   | Check login without email            | Login page is open           | Leave email blank, enter password, click Sign In | Blank email, Test456@     | Email validation should appear.         | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_06  | Login   | Check login without password         | Registered account exists    | Enter email, leave password blank, click Sign In | Registered email, blank password | Password validation should appear. | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_07  | Login   | Check invalid email format           | Login page is open           | Enter incorrectly formatted email and click Sign In | testuser.gmail.com     | Invalid email format should be identified. | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_08  | Login   | Check password masking               | Login page is open           | Enter password and observe the characters        | Secure789@               | Password should appear masked.          | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_09  | Login   | Check email with surrounding spaces  | Registered account exists    | Enter email with spaces, enter password, click Sign In | user456@gmail.com with spaces | Spaces should be handled appropriately. | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| LOG_TC_10  | Login   | Check password case sensitivity      | Registered account exists    | Enter email and password with changed casing     | secure789@                | Login should be rejected if password differs. | Pending Execution|
+------------+---------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+


Module 2: Cart Page – 10 Test Cases
Module: Shopping Cart
Objective: Verify that users can add products, view cart items, update quantities, remove products, and proceed to checkout.

+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| Test Case  | Scenario | Title                                | Preconditions                 | Test Steps                                       | Test Data                 | Expected Outcome                         | Actual Outcome   |
| ID         |          |                                      |                              |                                                  |                           |                                          |                  |
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_01 | Cart     | Verify adding an item to cart        | Product catalogue is open    | Select product, click Add to Cart and open cart  | Red Tshirt - $69.99       | Product should appear in the cart.       | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_02 | Cart     | Verify product information in cart   | One product is added         | Open cart and check product details              | Red Tshirt                | Product details should display correctly. | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_03 | Cart     | Verify increasing product quantity   | One product is added         | Open cart, change quantity from 1 to 3 and update | Quantity: 3             | Updated quantity should be displayed.   | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_04 | Cart     | Verify subtotal after quantity update| One product is added         | Change quantity to 3, update cart and check subtotal | $69.99 x 3             | Subtotal should be $209.97.              | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_05 | Cart     | Verify removing an item              | Cart contains a product      | Open cart and click Remove beside the product    | Red Tshirt                | Selected product should be removed.     | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_06 | Cart     | Verify empty cart after removing items | Multiple products added    | Open cart, remove all products and check page    | Red Tshirt, Sports Shoes  | Empty-cart message should appear.        | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_07 | Cart     | Verify adding multiple products      | Product catalogue is available | Add Red Tshirt, add Sports Shoes and open cart | Red Tshirt, Sports Shoes  | Both products should appear with prices. | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_08 | Cart     | Verify cart after browser refresh    | One product is added         | Open cart, refresh browser and check products    | Red Tshirt                | Product should remain in cart.           | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_09 | Cart     | Verify checkout navigation           | Cart contains an item        | Open cart and click Proceed to Checkout          | Red Tshirt                | User should navigate to checkout.        | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+
| SHOP_TC_10 | Cart     | Verify total price of multiple products | Two products are added   | Add both products, open cart and check subtotal  | $69.99 + $55.00           | Subtotal should be $124.99.              | Pending Execution|
+------------+----------+--------------------------------------+------------------------------+--------------------------------------------------+---------------------------+------------------------------------------+------------------+