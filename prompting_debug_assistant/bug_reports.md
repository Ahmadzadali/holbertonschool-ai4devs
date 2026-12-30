# Debugging Reports

## Bug Report – bug1.py

- **File Name:** bug1.py
- **Bug Summary:** The program contained a syntax error in the for loop.
- **Root Cause:** The colon (`:`) was missing at the end of the for loop declaration.
- **Resolution:**
  - **AI Suggestion:** Add the missing colon to fix the syntax error.
  - **Manual Edits:** Added the colon and created tests to verify total and average calculations.
  - **Before:** `for number in prices`
  - **After:** `for number in prices:`
- **Lessons Learned:** Python requires a colon after control statements such as for, while and if. Always check syntax before running a program.

## Bug Report – bug2.py

- **File Name:** bug2.py
- **Bug Summary:** The discount calculation produced an incorrect result.
- **Root Cause:** The discount was calculated using `total * 10` instead of `total * 0.10`.
- **Resolution:**
  - **AI Suggestion:** Use 0.10 to calculate a 10% discount.
  - **Manual Edits:** Updated the multiplier and added assertions for different input values.
  - **Before:** `discount = total * 10`
  - **After:** `discount = total * 0.10`
- **Lessons Learned:** Percentage calculations must use the correct decimal multiplier. Test calculations with different input values.

## Bug Report – bug3.js

- **File Name:** bug3.js
- **Bug Summary:** The program attempted to access properties of a null user object.
- **Root Cause:** The user variable was initialized with null, so accessing its name, email and age properties caused a TypeError.
- **Resolution:**
  - **AI Suggestion:** Initialize the user variable with a valid object.
  - **Manual Edits:** Added a valid user object and console.assert() tests to verify its properties.
  - **Before:** `let user = null;`
  - **After:** `let user = { name: "Ali", email: "ali@example.com", age: 20 };`
- **Lessons Learned:** Always validate objects before accessing their properties. Null values cannot be accessed like regular objects.

## Bug Report – bug4.py

- **File Name:** bug4.py
- **Bug Summary:** The program did not include the final number when generating a range or calculating a sum.
- **Root Cause:** The range() function used `range(1, n)`, which excludes the ending value.
- **Resolution:**
  - **AI Suggestion:** Change the range to `range(1, n + 1)`.
  - **Manual Edits:** Updated the loops and added assertions to verify the sum.
  - **Before:** `range(1, n)`
  - **After:** `range(1, n + 1)`
- **Lessons Learned:** Python's range() function excludes its stop value. Always consider this behavior when working with numeric ranges.

## Bug Report – bug5.cs

- **File Name:** bug5.cs
- **Bug Summary:** The program attempted to multiply a string price by an integer quantity.
- **Root Cause:** The price variable was stored as a string instead of a numeric value.
- **Resolution:**
  - **AI Suggestion:** Convert the string price to an integer before multiplication.
  - **Manual Edits:** Used int.Parse() and added a test to verify the calculated total.
  - **Before:** Multiplying the string price directly by quantity.
  - **After:** `int numericPrice = int.Parse(price);`
  - **Calculation:** `int total = numericPrice * quantity;`
- **Lessons Learned:** Data types must be compatible when performing arithmetic operations. Convert string values to numeric types before mathematical calculations.