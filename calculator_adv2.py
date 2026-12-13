class Calculator:

    def __init__(self, a):
        self.a=a

    def addition(self):
        return self.a+self.b

    def subtraction(self):
        return self.a-self.b

    def multiplication(self):
        return self.a*self.b

    def division(self):
        return self.a/self.b

    def decide_operator(self):
        for op in "+-*/":
            if op in self.a:
                num1, num2 = self.a.split(op)

                num1 = float(num1)
                num2 = float(num2)

                if op == "+":
                    print("Result =", num1 + num2)

                elif op == "-":
                    print("Result =", num1 - num2)

                elif op == "*":
                    print("Result =", num1 * num2)

                elif op == "/":
                    if num2 == 0:
                        print("Cannot divide by zero")
                    else:
                        print("Result =", num1 / num2)

                break
        else:
            print("Invalid expression")




class Main:
    a = input()
    obj= Calculator(a)
    print(obj.decide_operator())