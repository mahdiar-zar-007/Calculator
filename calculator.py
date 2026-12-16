def calculate(num1 , op, num2):
    if op == "+":
        return num1 + num2
    elif op == "-":
        return num1 - num2
    elif op == "*":
        return num1 * num2
    elif op == "/":
        if num2 == 0:
            return "Error"
        return num1 / num2
    else:
        return "Please Enter A Valid Operator"
    