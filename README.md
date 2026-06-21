# Password Strength Checker

A simple Python project that evaluates password security using common password-strength rules.

## Features

- Length Check
- Uppercase Letter Check
- Lowercase Letter Check
- Number Check
- Special Character Check
- Strength Score Calculation
- Security Improvement Suggestions

## Skills Demonstrated

- String Processing
- Functions
- Conditional Logic
- Input Validation
- Security Awareness

## Project Structure

```text
password-strength-checker/
│
├── password_strength_checker.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How It Works

The analyzer checks whether a password contains:

- At least 8 characters
- Uppercase letters
- Lowercase letters
- Numbers
- Special characters

Based on these checks, it assigns a strength score and category.

## Run the Project

Clone the repository:

```bash
git clone https://github.com/dhillon65/password-strength-checker.git
```

Navigate into the project:

```bash
cd password-strength-checker
```

Run the program:

```bash
python password_strength_checker.py
```

## Example

Input:

```text
Password@123
```

Output:

```text
Strength Score : 5/5
Strength Level : Strong
```

## License

This project is open source and available under the MIT License.