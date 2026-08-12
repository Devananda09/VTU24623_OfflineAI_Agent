def Calculator(a , b, opr):
    if opr == "add":
        return a + b
    elif opr == "sub":
        return a - b
    elif opr == "mul":
        return a * b
    elif opr == "div":
        return a / b
    else:
        return "Invalid operator"
