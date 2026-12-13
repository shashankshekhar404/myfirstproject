#using eval()

class Calculator:

    def __init__(self, a):
        self.a=a

    def calculate(self):
        result = eval(self.a)
        return result

class Main:
    a = input()
    obj= Calculator(a)
    print(obj.calculate())