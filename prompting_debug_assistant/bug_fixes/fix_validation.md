# Fix Validation Report

## Bug 1 – bug1_fixed.py

- **Input:** prices = [10, 20, 30, 40]
- **Expected Output:** Total = 100, Average = 25
- **Actual Output:** Bug 1 tests passed!
- **Test Method:** Python assertions.
- **Manual Tweaks:** Added the missing colon to the for loop.
- **Result:** ✔ PASS – Both assertions passed successfully.

## Bug 2 – bug2_fixed.py

- **Input:** price = 20, quantity = 5
- **Expected Output:** 90
- **Actual Output:** Bug 2 tests passed!
- **Test Method:** Python assertions.
- **Manual Tweaks:** Changed the discount multiplier from 10 to 0.10.
- **Result:** ✔ PASS – Both discount calculations passed successfully.

## Bug 3 – bug3_fixed.js

- **Input:** Valid user object with name, email and age.
- **Expected Output:** User information displayed without errors.
- **Actual Output:**
  - User information:
  - Name: Ali
  - Email: ali@example.com
  - Age: 20
  - Bug 3 tests passed!
- **Test Method:** JavaScript console.assert() tests.
- **Manual Tweaks:** Replaced null with a valid user object and added assertions for user properties.
- **Result:** ✔ PASS – All three assertions passed successfully.

## Bug 4 – bug4_fixed.py

- **Input:** n = 5
- **Expected Output:** Numbers 1, 2, 3, 4, 5 and Sum = 15.
- **Actual Output:**
  - Numbers from 1 to 5
  - 1
  - 2
  - 3
  - 4
  - 5
  - Sum: 15
  - Bug 4 tests passed!
- **Test Method:** Python assertions.
- **Manual Tweaks:** Changed range(1, n) to range(1, n + 1).
- **Result:** ✔ PASS – Both sum calculations passed successfully.

## Bug 5 – bug5_fixed.cs

- **Input:** price = "20", quantity = 3
- **Expected Output:** Total = 60
- **Actual Output:**
  - Total: 60
  - Bug 5 tests passed!
- **Test Method:** C# exception-based assertion.
- **Manual Tweaks:** Converted the string price to an integer using int.Parse().
- **Result:** ✔ PASS – The calculated total matched the expected value.