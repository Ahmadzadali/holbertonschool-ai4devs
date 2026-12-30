# Reflection on AI-Assisted Debugging

## Introduction

During this project, I used AI assistance to identify, understand, and fix five programming bugs in Python, JavaScript, and C#. The main goal was to evaluate how effectively AI can support debugging and whether its suggestions can be trusted without additional verification. I provided buggy code to AI, analyzed its recommendations, applied the suggested changes, and prepared tests to validate the corrected programs. This process helped me understand both the advantages and limitations of AI-assisted software development.

## AI Strengths

AI performed particularly well when identifying simple and clearly defined programming errors. Bug 1, which involved a missing colon in a Python for loop, was one of the easiest problems to solve. AI quickly recognized the syntax error and suggested adding the missing colon.

Bug 2 was also relatively easy. The discount calculation used `total * 10` instead of `total * 0.10`. AI correctly identified the incorrect multiplier and provided a straightforward solution.

Another useful example was Bug 4. AI recognized that Python's `range()` function excludes its ending value and recommended changing `range(1, n)` to `range(1, n + 1)`. These examples demonstrated that AI can quickly recognize common programming mistakes and explain standard solutions.

Overall, AI reduced the time required to investigate errors and provided useful explanations across different programming languages.

## AI Weaknesses

Although AI was helpful, its suggestions still required careful review. Bug 3 involved accessing properties of a null JavaScript object. Replacing null with a valid user object solved the immediate problem, but a more general solution could also include input validation to handle missing or invalid user data.

Bug 5 demonstrated another limitation. AI suggested converting a string into an integer using `int.Parse()`. This works for valid numeric input, but it can produce an exception if the string contains invalid data. Therefore, additional validation or `int.TryParse()` could make the solution more reliable.

The validation process also revealed an important documentation weakness: the initial report contained "Pending execution" instead of actual test results. This showed that describing a test is not the same as executing it and proving that the fix works.

## Human Role

Human intervention was important throughout the project. I had to review AI-generated code, understand the proposed changes, create additional assertions, and check whether the expected outputs matched the actual results.

Human intuition was especially necessary when considering edge cases and deciding whether a solution was reliable beyond the specific test inputs. AI could suggest a correction, but I remained responsible for verifying its correctness and documenting the evidence.

## Conclusion

This project demonstrated that AI can be a valuable debugging assistant, particularly for syntax errors, incorrect calculations, and common programming mistakes. It made the debugging process faster by reducing the time spent identifying possible causes.

However, AI is not always completely reliable. Its suggestions may overlook edge cases, input validation, or broader design problems. My trust in AI is therefore moderate to high for simple errors, but every important suggestion should be reviewed and tested.

In real-world software development, AI should support developers rather than replace them. The best results come from combining AI's speed and knowledge with human reasoning, practical experience, and systematic testing.