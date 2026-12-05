class Number:
    def __init__(self, num):
        self.num = int(num)

    def __str__(self):
        return str(self.num)

    def __add__(self, other):
        return Number(self.num + other.num)

    def __sub__(self, other):
        return Number(self.num - other.num)

    def __mul__(self, other):
        return Number(self.num * other.num)

    def __truediv__(self, other):
        # Integer division ensures self.num remains an integer as specified
        return Number(self.num // other.num)


if __name__ == "__main__":
    n1 = Number(25)
    n2 = Number(5)
    n3 = Number(30)
    n4 = Number(20)
    n5 = Number(125)

    # 4 separate expressions demonstrating each operator
    res_add = n1 + n2
    print(f"{n1} + {n2} = {res_add}")

    res_sub = n1 - n2
    print(f"{n1} - {n2} = {res_sub}")

    res_mul = n1 * n2
    print(f"{n1} * {n2} = {res_mul}")

    res_div = n1 / n2
    print(f"{n1} / {n2} = {res_div}")

    # 5th expression using all 4 operators
    res_combined = (n3 + n4 * n2) / n5
    print(f"({n3} + {n4} * {n2}) / {n5} = {res_combined}")