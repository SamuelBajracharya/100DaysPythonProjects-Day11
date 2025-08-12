# Basic Calculator (Python)

This is a simple **command-line calculator** written in Python.  
It allows the user to perform basic arithmetic operations with error handling.

## Features
- Addition
- Subtraction
- Multiplication
- Division
- Power (Exponentiation)
- Handles invalid inputs and division by zero gracefully

## Project Structure
```
project-folder/
│
├── main.py                   # Main program that interacts with the user
├── exceptional_calculator.py # Calculator logic and error handling
└── README.md                  # Project documentation
```

## How to Run
1. Make sure you have **Python 3** installed on your system.
2. Save both `main.py` and `exceptional_calculator.py` in the same folder.
3. Open a terminal in that folder and run:
```bash
python main.py
```
4. Follow the on-screen prompts to perform calculations.

## Example Usage
```
Welcome to the Basic Calculator!
Select an operation:
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Power
6. Exit Program.
Enter your choice (1-6): 1
Enter the first number: 10
Enter the second number: 5
The result is: 15.0
```

## Error Handling
- If the user enters a non-numeric value, they are prompted again.
- If the user attempts to divide by zero, a friendly error message is displayed.
- Invalid menu options are handled without crashing the program.

## Requirements
- Python 3.x
- No external dependencies

## License
This project is released under the MIT License.
