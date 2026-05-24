def calculate(a, op, b):
    if op == "+":
        return a + b
    if op == "-":
        return a - b
    if op == "*":
        return a * b
    if op == "/":
        if b == 0:
            raise ValueError("除数不能为 0")
        return a / b
    raise ValueError("不支持的运算符")

print(calculate(10, "+", 5))   # 15
print(calculate(10, "-", 5))   # 5
print(calculate(10, "*", 5))   # 50
print(calculate(10, "/", 5))   # 2.0