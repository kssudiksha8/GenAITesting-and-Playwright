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

