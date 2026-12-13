class Calculator:

    def __init__(self, a,opp,b):
        self.a=a
        self.b=b
        self.opp=opp

    def addition(self):
        return self.a+self.b

    def subtraction(self):
        return self.a-self.b

    def multiplication(self):
        return self.a*self.b

    def division(self):
        return self.a/self.b

    def decide_operator(self):
        output = 0
        if self.opp == '+':
            output = self.addition()
            return output
        elif self.opp == '-':
            output = self.subtraction()
            return output
        elif self.opp == '*':
            output = self.multiplication()
            return output
        elif self.opp == '/':
            output = self.division()
            return output
        else:
            return "invalid operator"



class Main:
    a = int(input())

    opp = input()
    b = int(input())
    obj= Calculator(a,opp,b)
    print(obj.decide_operator())