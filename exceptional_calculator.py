def add_num(num1, num2):
    return num1 + num2


def subtract_num(num1, num2):
    return num1 - num2


def multiply_num(num1, num2):
    return num1 * num2


def divide_num(num1, num2):
    return num1 / num2


def pow_num(num1, num2):
    return num1**num2


choices = {
    "1": lambda n1, n2: add_num(n1, n2),
    "2": lambda n1, n2: subtract_num(n1, n2),
    "3": lambda n1, n2: multiply_num(n1, n2),
    "4": lambda n1, n2: divide_num(n1, n2),
    "5": lambda n1, n2: pow_num(n1, n2),
}


def exceptional_calculator(choice, num1, num2):
    try:
        if choice in choices:
            method = choices[choice]
            result = method(num1, num2)
            return result
        else:
            print("Choice not found. Please try again.")
            return 0
    except ValueError as val:
        print(f"Error: {val}")
        return 0
    except ZeroDivisionError as zero:
        print(f"Error: {zero}")
        return 0
    except Exception as e:
        print(f"Error: {e}")
        return 0
